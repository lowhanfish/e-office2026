"""Impor data referensi BKN dari Excel ke database SIMPEG.

Dijalankan dari folder `server`:

    ./venv/bin/python -m scripts.import_referensi              # simulasi, database tidak diubah
    ./venv/bin/python -m scripts.import_referensi --jalankan   # benar-benar menambah data

Pilihan lain:
    --tabel ref_lokasi ref_jns_lokasi   hanya tabel tertentu
    --contoh 10                         jumlah contoh masalah yang ditampilkan

Aturan:
- Hanya MENAMBAH data. Data yang sudah ada tidak diubah dan tidak dihapus.
- Kode yang sudah ada dilewati.
- Kode yang beda penulisan saja (misalnya "01" dan "1") dilewati dan dilaporkan.
- Semua tabel disimpan dalam satu transaksi: kalau ada yang gagal, tidak ada yang tersimpan.
"""
import argparse
import asyncio
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from sqlalchemy import Boolean, bindparam, insert, select, update

from app.db.session_simpeg import AsyncSessionLocal, engine
from app.models.simpeg.master import models as m
from scripts.xlsx_reader import Workbook

DEFAULT_FILE = Path(__file__).resolve().parents[2] / "ref" / "tabref_BKN_referensi BKN.xlsx"
CREATED_BY = "import-excel"
BATCH = 2000


@dataclass
class Spec:
    model: type
    sheet: str | None = None
    # nama kolom di model -> nama judul kolom di Excel
    columns: dict = field(default_factory=dict)
    # kolom model -> model rujukan (nilainya harus ada di kolom `kode` model itu)
    refs: dict = field(default_factory=dict)
    # data tetap, bila tidak berasal dari tabel di Excel
    fixed: list | None = None
    # kode berupa angka dilengkapi nol di depan sampai panjang ini
    pad: int = 0
    # pembaca khusus untuk sheet yang susunannya tidak berupa satu tabel biasa
    reader: Callable | None = None
    # kolom model yang berisi nama
    name: str = "nama"
    # sumber tambahan untuk tabel yang sudah punya sumber utama
    merge: bool = False
    # kolom yang merujuk tabelnya sendiri: diisi setelah semua baris tersimpan
    self_ref: str | None = None


def simple(model, sheet, code="ID", name="NAMA", **extra):
    return Spec(model, sheet, {"kode": code, "nama": name, **extra})


def section(book: Workbook, sheet: str, start: str, stop: str | None):
    """Satu bagian dari sheet yang berisi beberapa tabel id/nama bertumpuk."""
    active = False
    rows = []
    for row in book.rows(sheet):
        first = row.get(0, "")
        if first.upper().startswith(start):
            active = True
        elif stop and first.upper().startswith(stop):
            break
        elif active and first and first.lower() != "id":
            rows.append({"kode": first, "nama": row.get(1)})
    return rows


def single_column(book: Workbook, sheet: str, title: str):
    """Sheet satu kolom: nilainya dipakai sebagai kode sekaligus nama."""
    values = [" ".join(row[0].split()) for row in book.rows(sheet) if 0 in row]
    return [{"kode": v, "nama": v} for v in values if v != title]


def imut(book: Workbook, code: int, name: int, parent_column: str | None = None, parent: int | None = None):
    """Sheet IMUT memuat empat tabel berdampingan, mulai baris ketiga."""
    rows = []
    for number, row in enumerate(r for r in book.rows("IMUT") if r):
        if number < 2 or code not in row:
            continue
        data = {"kode": row[code], "nama": row.get(name)}
        if parent_column:
            data[parent_column] = row.get(parent)
        rows.append(data)
    return rows


def dokumen(book: Workbook):
    """Kolom `mandatory` ditulis true/false/1 di Excel."""
    spec = Spec(None, "REF_DOKUMEN", {
        "kode": "id", "layanan_nama": "detail_layanan_nama", "document": "document",
        "file_type": "file_type", "link_proses": "link_proses", "mandatory": "mandatory",
    })
    flags = {"true": "1", "1": "1", "false": "0", "0": "0"}
    rows = list(read_table(book, spec))
    for row in rows:
        if row["mandatory"] is not None:
            row["mandatory"] = flags.get(row["mandatory"].lower(), row["mandatory"])
    return rows


# urutan penting: tabel rujukan harus lebih dulu
SPECS = [
    simple(m.Agama, "AGAMA_ID"),
    simple(m.RefGolongan, "GOLONGAN_ID", nama_pangkat="NAMA PANGKAT", gol_pppk="GOL PPPK"),
    simple(m.RefRiwayat, "JENIS_RIWAYAT"),
    simple(m.RefJnsPegawai, "JENIS_PEGAWAI_ID"),
    simple(m.RefStatusHidup, "STATUS_HIDUP"),
    simple(m.RefJnsKawin, "JENIS_KAWIN_ID"),
    simple(m.JenisIdDokumen, "JENIS_ID_DOKUMEN_ID"),
    simple(m.RefKedudukanHukum, "KEDUDUKAN_HUKUM_ID"),
    simple(m.RefJnsMutasi, "JENIS_MUTASI"),
    simple(m.RefPenugasan, "JENIS_PENUGASAN"),
    simple(m.RefJnsKp, "JENIS_KP_ID"),
    simple(m.RefJnsPengadaan, "JENIS_PENGADAAN_ID"),
    simple(m.RefJnsPensiun, "JENIS_PENSIUN"),
    simple(m.RefJnsPemberhentian, "JENIS_PEMBERHENTIAN"),
    simple(m.RefHukdis, "JENIS_HUKUMAN_ID - hukuman", jenis_tingkat_hukuman_id="JENIS_TINGKAT_HUKUMAN_ID"),
    simple(m.RefKPKN, "KPKN"),
    Spec(
        m.RefJenjangJabatan, "REF_JENJANG_JABATAN",
        {"kode": "id", "nama": "nama", "asn_jenis_jabatan_id": "asn_jenis_jabatan_id",
         "level_kompetensi_jabatan": "level_kompetensi_jabatan"},
        refs={"asn_jenis_jabatan_id": m.RefAsnJenisJabatan, "level_kompetensi_jabatan": m.RefLevelKompetensiAsn},
    ),
    Spec(
        m.RefJabatanFungsional, "JABATAN_FUNGSIONAL_ID",
        {"kode": "ID", "nama": "NAMA", "bup_usia": "BUP_USIA", "ref_kel_jabatan_id": "KEL_JABATAN_ID",
         "jenjang": "JENJANG", "status": "STATUS", "kode_cepat": "CEPAT_KODE"},
        refs={"ref_kel_jabatan_id": m.KelJabatan, "jenjang": m.RefJenjangJabatanFungsional},
    ),
    simple(m.RumpunPendidikan, "RUMPUN_PENDIDIKAN", kode_cepat="cepat_kode"),
    # di Excel tersimpan sebagai angka (5), sedangkan sheet pendidikan merujuk "05"
    Spec(m.RefTKPendidikan, "PENDIDIKAN",
         {"kode": "ID", "nama": "NAMA", "group_tk_pend_nm": "GROUP_TK_PEND_NM"}, pad=2),
    Spec(
        m.RefPendidikan, "PENDIDIKAN",
        {"kode": "ID", "ref_tk_pendidikan_id": "TK_PENDIDIKAN_ID", "nama": "NAMA", "status": "STATUS"},
        refs={"ref_tk_pendidikan_id": m.RefTKPendidikan},
    ),
    # kode dan arti jenis lokasi diambil dari keterangan kolom JENIS di sheet LOKASI
    Spec(m.RefJnsLokasi, fixed=[
        {"kode": kode, "nama": nama} for kode, nama in [
            ("NG", "Negara"), ("KA", "Kota Asing"), ("P", "Provinsi"),
            ("KB", "Kabupaten/Kota"), ("KC", "Kecamatan"), ("DE", "Desa/Kelurahan"),
        ]
    ]),
    Spec(
        m.RefLokasi, "LOKASI",
        {
            "kode": "ID", "kanreg_id": "KANREG_ID", "ref_lokasi_id": "LOKASI_ID", "nama": "NAMA",
            "ref_jns_lokasi_id": "JENIS", "jenis_kabupaten": "JENIS_KABUPATEN", "kode_cepat": "CEPAT_KODE",
        },
        refs={"ref_jns_lokasi_id": m.RefJnsLokasi}, self_ref="ref_lokasi_id",
    ),
    # sheet tempat lahir: hanya ID yang belum ada di sheet LOKASI yang ditambahkan
    Spec(
        m.RefLokasi, "KABUPATEN_ID",
        {"kode": "ID", "ref_lokasi_id": "LOKASI_ID", "nama": "NAMA", "ref_jns_lokasi_id": "JENIS"},
        refs={"ref_jns_lokasi_id": m.RefJnsLokasi}, merge=True, self_ref="ref_lokasi_id",
    ),
    simple(m.RefJabatanFungsionalUmum, "JABATAN_FUNGSIONAL_UMUM_ID", kode_cepat="CEPAT_KODE", status="STATUS"),
    Spec(
        m.RefSubJabatan, "SUB_JABATAN",
        {"kode": "id", "ref_kel_jabatan_id": "kel_jabatan_id", "nama": "nama", "status": "status_aktif"},
        refs={"ref_kel_jabatan_id": m.KelJabatan},
    ),
    Spec(m.Satker, "SATUAN_KERJA_ID",
         {"kode": "ID (SATUAN_KERJA_ID)", "nama": "NAMA", "instansi_id": "INSTANSI_ID"},
         refs={"instansi_id": m.Instansi}),
    Spec(m.RefAlasanHukdis, "ALASAN_HUKUMAN_DISIPLIN", {"kode": "ID", "nama": "NAMA", "keterangan": "KETERANGAN"}),
    Spec(m.RefCltn, "CLTN_ID - cuti", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefKelPenghargaan, "Kel_Jenis_Harga", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefJnsPenghargaan, "HARGA_ID -   penghargaan", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefSkalaPenghargaan, "Skala_Harga", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefLatihanStruktural, "latihan struktural", {"kode": "id", "nama": "nama", "eselon_level": "eselon_level"}),
    Spec(m.RefJnsDiklat, "jenis diklat", {"kode": "id", "nama": "jenis_diklat", "jenis_kursus_sertipikat": "jenis_kursus_sertipikat"}),
    Spec(m.RefJnsKursus, "JENIS_KURSUS", {"kode": "JENIS_KURSUS_ID", "nama": "NAMA", "kode_cepat": "CEPAT_KODE"}),
    Spec(m.RefJnsSertifikasi, "JENIS_SERTIFIKASI", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefLembagaSertifikasi, "REF_LEMBAGA_SERTIFIKASI", {"kode": "id", "nama": "nama", "status": "status"}),
    Spec(m.RefRumpunSertifikasi, "RUMPUN_JABATAN_SERTIFIKASIKURSU", {"kode": "id", "nama": "nama"}),
    Spec(m.RefJnsKompetensi, "JENIS_KOMPETENSI", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefTujuanPenkom, "REF_TUJUAN_PENKOM", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefMetodePenkom, "REF_METODE_PENKOM", {"kode": "id", "nama": "nama", "peraturan": "peraturan"}),
    Spec(m.RefKuadranNilai, "REF_KUADRAN_NILAI", reader=lambda book: section(book, 'REF_KUADRAN_NILAI', 'KUADRAN', 'PERILAKU')),
    Spec(m.RefPerilakuKinerja, "REF_KUADRAN_NILAI", reader=lambda book: section(book, 'REF_KUADRAN_NILAI', 'PERILAKU', None)),
    Spec(m.RefKoefisien, "REF_KOEFISIEN", {"kode": "id", "nama": "jabatan", "kriteria": "kriteria", "persentase": "persentase", "keterangan": "keterangan", "jenjang": "jenjang"}, refs={"jenjang": m.RefJenjangJabatanFungsional}),
    Spec(m.RefPeriodik, "REF_PERIODIK", {"kode": "id", "nama": "nama"}),
    Spec(m.RefJnsAnak, "JENIS_ANAK", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefJnsDokumenKeluarga, "JENIS_DOKUMEN_ANAK_PASANGAN", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefProfesi, "PROFESI_ID", {"kode": "ID", "nama": "NAMA"}),
    Spec(m.RefJnsKepanitiaan, "JENIS_KEPANITIAAN", {"kode": "JENIS_ORGANISASI", "nama": "NAMA"}),
    Spec(m.RefPeraturanHukdis, "NO PP HUKDIS", reader=lambda book: single_column(book, 'NO PP HUKDIS', 'NO')),
    Spec(m.RefKategoriWasdal, "IMUT", reader=lambda book: imut(book, 0, 1)),
    Spec(m.RefKategoriDetailWasdal, "IMUT", refs={"ref_kategori_wasdal_id": m.RefKategoriWasdal}, reader=lambda book: imut(book, 3, 5, 'ref_kategori_wasdal_id', 4)),
    Spec(m.RefSubKategoriWasdal, "IMUT", refs={"ref_kategori_detail_wasdal_id": m.RefKategoriDetailWasdal}, reader=lambda book: imut(book, 7, 8, 'ref_kategori_detail_wasdal_id', 9)),
    Spec(m.RefRumpunSubKategoriWasdal, "IMUT", refs={"ref_sub_kategori_wasdal_id": m.RefSubKategoriWasdal}, reader=lambda book: imut(book, 11, 12, 'ref_sub_kategori_wasdal_id', 13)),
    Spec(m.RefDokumen, "REF_DOKUMEN", reader=dokumen, name="document"),
]


def read_table(book: Workbook, spec: Spec):
    """Cari baris judul yang memuat semua kolom, lalu baca data di bawahnya."""
    wanted = {column: title.lower() for column, title in spec.columns.items()}
    positions = None

    for row in book.rows(spec.sheet):
        if positions is None:
            titles = {}
            for index, value in sorted(row.items()):
                titles.setdefault(value.lower(), index)
            if all(title in titles for title in wanted.values()):
                positions = {column: titles[title] for column, title in wanted.items()}
            continue

        first = row.get(positions["kode"], "")
        if first.upper().startswith("META") or first == "Name":
            return
        if not first:
            continue

        yield {column: row.get(index) for column, index in positions.items()}

    if positions is None:
        raise ValueError(f"Judul kolom tidak ditemukan di sheet {spec.sheet}: {list(spec.columns.values())}")


def code_key(code: str) -> str:
    """'01' dan '1' dianggap kode yang sama."""
    code = code.strip().upper()
    return str(int(code)) if code.isdigit() else code


def check_values(table, data: dict):
    """Sesuaikan tipe dan periksa aturan kolom. Hasil: alasan penolakan atau None."""
    for column in table.columns:
        if column.name not in data:
            continue
        value = data[column.name]

        if isinstance(column.type, Boolean):
            if value not in (None, "0", "1"):
                return f"{column.name} bukan 0/1: {value}"
            data[column.name] = None if value is None else value == "1"
            if data[column.name] is None and not column.nullable:
                return f"{column.name} kosong"
            continue

        if value is None:
            if not column.nullable:
                return f"{column.name} kosong"
            continue

        length = getattr(column.type, "length", None)
        if length and len(value) > length:
            return f"{column.name} lebih dari {length} karakter"
    return None


async def run(args):
    book = Workbook(args.file)
    selected = [s for s in SPECS if not args.tabel or s.model.__tablename__ in args.tabel]
    if args.tabel:
        unknown = set(args.tabel) - {s.model.__tablename__ for s in SPECS}
        if unknown:
            raise SystemExit(f"Tabel tidak dikenal: {', '.join(sorted(unknown))}")

    planned_codes: dict[str, set] = {}  # kode yang akan tersedia setelah impor
    total_new = 0
    deferred = []  # (model, kolom, kode, kode induk)

    async with AsyncSessionLocal() as db:
        async def codes_of(model):
            name = model.__tablename__
            if name not in planned_codes:
                result = await db.execute(select(model.kode))
                planned_codes[name] = {str(c).strip() for c in result.scalars()}
            return planned_codes[name]

        for spec in selected:
            table = spec.model.__table__
            existing = (await db.execute(select(spec.model.kode, getattr(spec.model, spec.name)))).all()
            by_code = {str(code).strip().upper(): str(name or "").strip() for code, name in existing}
            by_key = {code_key(code): code for code in by_code}

            if spec.fixed is not None:
                rows = spec.fixed
            elif spec.reader:
                rows = spec.reader(book)
            else:
                rows = list(read_table(book, spec))

            new, rejected, conflicts, differs = [], [], [], []
            others = {}  # kolom unik selain kode -> nilai yang sudah terpakai
            for column in table.columns:
                if column.unique and column.name != "kode":
                    used = (await db.execute(select(column))).scalars()
                    others[column.name] = {str(v).strip() for v in used if v is not None}
            skipped = 0
            seen = set()
            # termasuk kode dari sumber sebelumnya pada tabel yang sama
            planned = {c.upper() for c in await codes_of(spec.model)} if spec.merge else set()

            if spec.pad:
                rows = [{**r, "kode": r["kode"].zfill(spec.pad)} for r in rows]

            for raw in rows:
                data = dict(raw)
                code = data["kode"]
                upper = code.upper()

                if upper in seen:
                    rejected.append((code, "kode ganda di Excel"))
                    continue
                seen.add(upper)

                if upper in by_code:
                    skipped += 1
                    if by_code[upper].lower() != str(data.get(spec.name) or "").lower():
                        differs.append((code, by_code[upper], data.get(spec.name)))
                    continue

                if upper in planned:
                    skipped += 1
                    continue

                if code_key(code) in by_key:
                    conflicts.append((code, by_key[code_key(code)], data.get(spec.name)))
                    continue

                reason = check_values(table, data)
                if reason is None:
                    for column, target in spec.refs.items():
                        if data[column] is not None and data[column] not in await codes_of(target):
                            reason = f"{column} tidak ada di {target.__tablename__}: {data[column]}"
                            break
                if reason is None:
                    for column, used in others.items():
                        if data.get(column) is not None and str(data[column]) in used:
                            reason = f"{column} sudah dipakai data lain: {data[column]}"
                            break
                if reason:
                    rejected.append((code, reason))
                    continue

                for column, used in others.items():
                    used.add(str(data.get(column)))
                data["created_by"] = CREATED_BY
                new.append(data)

            (await codes_of(spec.model)).update(d["kode"] for d in new)
            excel_codes = {code_key(r["kode"]) for r in rows}
            outside = [(code, name) for code, name in by_code.items() if code_key(code) not in excel_codes]

            print(f"\n{table.name}  (sumber: {spec.sheet or 'daftar tetap'})")
            print(f"  di Excel {len(rows)} | di database {len(existing)} | akan ditambah {len(new)} | "
                  f"sudah ada {skipped} | bentrok kode {len(conflicts)} | ditolak {len(rejected)}")

            limit = args.contoh
            for code, old, name in conflicts[:limit]:
                print(f"    bentrok : Excel '{code}' ({name}) vs database '{old}' ({by_code[old]})")
            for code, reason in rejected[:limit]:
                print(f"    ditolak : {code} -> {reason}")
            if differs:
                print(f"    nama beda pada {len(differs)} data lama, contoh: "
                      + "; ".join(f"{c}: '{a}' / Excel '{b}'" for c, a, b in differs[:min(limit, 3)]))
            if outside and not spec.merge:
                print(f"    {len(outside)} data di database tidak ada di Excel, contoh: "
                      + "; ".join(f"{c}={n}" for c, n in outside[:min(limit, 4)]))

            total_new += len(new)
            if args.jalankan and new:
                if spec.self_ref:
                    for data in new:
                        if data.get(spec.self_ref):
                            deferred.append((spec.model, spec.self_ref, data["kode"], data[spec.self_ref]))
                            data[spec.self_ref] = None
                for start in range(0, len(new), BATCH):
                    await db.execute(insert(spec.model), new[start:start + BATCH])

        if args.jalankan:
            for model, column in {(d[0], d[1]) for d in deferred}:
                available = {str(c) for c in (await db.execute(select(model.kode))).scalars()}
                pairs = [{"b_kode": kode, "b_induk": parent} for mdl, col, kode, parent in deferred
                         if (mdl, col) == (model, column) and parent in available]
                missing = sum(1 for mdl, col, _, parent in deferred if (mdl, col) == (model, column) and parent not in available)
                table = model.__table__
                statement = update(table).where(table.c.kode == bindparam("b_kode")).values({column: bindparam("b_induk")})
                for start in range(0, len(pairs), BATCH):
                    await (await db.connection()).execute(statement, pairs[start:start + BATCH])
                if missing:
                    print(f"{table.name}: {missing} data dikosongkan induknya karena induk tidak ditemukan")
            await db.commit()
            print(f"\nSELESAI: {total_new} data ditambahkan.")
        else:
            await db.rollback()
            print(f"\nSIMULASI: {total_new} data akan ditambahkan. Database tidak diubah.")

    await engine.dispose()


def main():
    parser = argparse.ArgumentParser(description="Impor data referensi dari Excel")
    parser.add_argument("--jalankan", action="store_true", help="simpan ke database")
    parser.add_argument("--file", default=DEFAULT_FILE, type=Path)
    parser.add_argument("--tabel", nargs="+", help="batasi pada tabel tertentu")
    parser.add_argument("--contoh", default=4, type=int, help="jumlah contoh masalah per tabel")
    asyncio.run(run(parser.parse_args()))


if __name__ == "__main__":
    main()
