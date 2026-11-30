# Planning Master Referensi SIMPEG

> Baca file ini setiap memulai sesi baru, dan perbarui setiap ada pekerjaan yang selesai.

Terakhir diperbarui: 29 November 2026
Sumber data referensi: `ref/tabref_BKN_referensi BKN.xlsx`

## Lanjutkan dari sini

1. Uji semua menu sekaligus di browser (menu di **Data Mastering → Data Source**)
2. Isi `ref_status_pegawai` (masih kosong). Usulan yang belum disetujui: `C` = CPNS, `P` = PNS
3. Lengkapi data yang ditolak saat impor: 226 jabatan fungsional, 202 satker, 86 pendidikan
4. Menunggu data: KTUA dan Kanreg
5. `RUMPUN_JABATAN_JF` dikerjakan sendiri oleh pemilik project

## Ringkasan

| Tahap | Pekerjaan | Status |
|---|---|---|
| 1 | CRUD master dasar (server + admin) | Selesai, **belum diuji di browser** |
| A | Master kecil untuk riwayat | Selesai, **belum diuji di browser** |
| R | Field bertanda `ref` di sheet `TASK` (**prioritas**) | 34 dari 35 selesai, KTUA jadi PR |
| B | Impor data Excel ke database | Selesai (database lokal) |
| D | Master Kanreg | Tertunda, menunggu data |
| E | Sisa master dari Excel | Selesai, data sudah diimpor |

## Sudah selesai (server + admin + menu)

- **Kepegawaian:** status pegawai, jenis pegawai, jenis kawin, status hidup, agama, golongan, kedudukan hukum, jenis ID dokumen, Taspen, jenis riwayat, jenis mutasi
- **Organisasi:** jenis instansi, jenis instansi ID, instansi, satker, sub unit kerja, unor
- **Wilayah dan keuangan:** jenis lokasi, lokasi, KPKN, KPPN
- **Jabatan:** eselon, ASN jenis jabatan, level kompetensi ASN, jenjang jabatan, jenjang jabatan fungsional, jenis jabatan, jenis jabatan umum, rumpun jabatan, rumpun jabatan JF, kelompok jabatan, jabatan fungsional, jabatan fungsional umum, jabatan struktural, sub jabatan
- **Pendidikan:** tingkat pendidikan, pendidikan

## Tahap A: master untuk riwayat (selesai)

| Master | Sheet Excel | Endpoint | Halaman admin | Baris di Excel |
|---|---|---|---|---|
| Jenis penugasan | `JENIS_PENUGASAN` | `ref_jns_penugasan` | `master-ref-jns-penugasan` | 5 |
| Jenis kenaikan pangkat | `JENIS_KP_ID` | `ref_jns_kp` | `master-ref-jns-kp` | 12 |
| Jenis pengadaan | `JENIS_PENGADAAN_ID` | `ref_jns_pengadaan` | `master-ref-jns-pengadaan` | 20 |
| Jenis pensiun | `JENIS_PENSIUN` | `ref_jns_pensiun` | `master-ref-jns-pensiun` | 10 |
| Jenis pemberhentian | `JENIS_PEMBERHENTIAN` | `ref_jns_pemberhentian` | `master-ref-jns-pemberhentian` | 16 |
| Jenis hukuman disiplin | `JENIS_HUKUMAN_ID - hukuman` | `ref_hukdis` | `master-ref-hukdis` | 21 |

Catatan:
- Migrasi `fdf4384e33d5` sudah diterapkan di database lokal.
- `ref_hukdis` berubah: `/read` menjadi GET berpaginasi, update memakai PATCH, delete memakai DELETE.
- Tingkat hukuman `R`, `S`, `B` ditampilkan sebagai Ringan, Sedang, Berat (tafsiran, perlu dipastikan).

## Tahap R: field `ref` di sheet `TASK`

Prioritas: kerjakan dulu baris bertulisan `ref`, karena merujuk ke sheet referensi.

- [x] 58 `lokasiKerjaId`: kode cepat menjadi 10 digit, kanreg boleh kosong, kolom jenis kabupaten ditambah, paginasi dan pencarian di server
- [x] 78 `kode_jenjang_jabatan`: kode dibuat unik, data tetap tampil walau master rujukannya kosong
- [ ] 96 `ktuaId`: **PR**, lihat bagian di bawah

Migrasi `f8af389a6fc4` sudah diterapkan di database lokal. Respons `ref_lokasi/read` berubah menjadi `{skip, limit, total, data}`, dan induk lokasi disimpan sebagai **kode** lokasi induk.

## PR (ditunda)

### KTUA (`ktuaId`, nomor 96, masih oranye)

- Kondisi: sheet `TASPEN_ID` hanya memuat `KTUA_ID` (31 ID berbeda). Nama KTUA tidak ditemukan di Excel. Sheet `TASK` juga menandainya "perlu verifikasi".
- Rekomendasi: jangan buat tabel master dulu. Saat modul biodata dibuat, simpan `ktuaId` beserta `ktuaNama` (field nomor 96 dan 97) dari data BKN. Dari pasangan itu tabel `ref_ktua` bisa disusun, atau dibuat langsung bila daftar resminya sudah ada.
- Jangan mengisi nama KTUA dari tebakan, misalnya dari nama kantor Taspen.

## Tahap B: impor data (selesai)

- [x] Skrip `server/scripts/import_referensi.py` (bawaan: simulasi, hanya menambah, satu transaksi)
- [x] Simulasi di database lokal: 133.089 data akan ditambahkan
- [x] Jalur simpan diuji di SQLite sementara, dijalankan dua kali tanpa data ganda
- [x] 30 baris data percobaan dihapus (cadangan: `server/outputs/backup-data-percobaan-20261129-221050.json`)
- [x] 133.089 data diimpor ke database lokal `simpeg_test` (kolom `created_by` = `import-excel`)
- [ ] Tambahkan tingkat pendidikan `42`, `47`, `49` lalu jalankan ulang (86 pendidikan belum masuk)

Dari folder `server`:

```bash
./venv/bin/python -m scripts.import_referensi              # simulasi
./venv/bin/python -m scripts.import_referensi --jalankan   # simpan
```

Temuan:
- KPPN tidak ada datanya di Excel, jadi tabelnya kosong
- 86 pendidikan ditolak: merujuk tingkat pendidikan yang tidak ada di tabel Excel (contoh `42`)
- 89 lokasi menunjuk induk yang tidak ada di Excel (tetap diimpor)
- Tidak termasuk skrip: instansi, unor, sub unit kerja, rumpun jabatan, kelompok jabatan, jabatan fungsional, jenis jabatan, eselon, Taspen, dan master lain yang tidak ada di daftar `SPECS`

## Tahap D: menunggu data

- [ ] Kanreg (`kanregId`): tabel nama Kanreg tidak ditemukan di Excel

## Tahap E: sisa master (selesai)

29 master: server, halaman admin, menu, dan spesifikasi impor. Migrasi `56876ac8c167` sudah diterapkan di database lokal.

| Master | Sheet Excel | Endpoint |
|---|---|---|
| Alasan Hukuman Disiplin | `ALASAN_HUKUMAN_DISIPLIN` | `ref_alasan_hukdis` |
| Jenis Cuti (CLTN) | `CLTN_ID - cuti` | `ref_cltn` |
| Kelompok Penghargaan | `Kel_Jenis_Harga` | `ref_kel_penghargaan` |
| Jenis Penghargaan | `HARGA_ID -   penghargaan` | `ref_jns_penghargaan` |
| Skala Penghargaan | `Skala_Harga` | `ref_skala_penghargaan` |
| Latihan Struktural | `latihan struktural` | `ref_latihan_struktural` |
| Jenis Diklat | `jenis diklat` | `ref_jns_diklat` |
| Jenis Kursus | `JENIS_KURSUS` | `ref_jns_kursus` |
| Jenis Sertifikasi | `JENIS_SERTIFIKASI` | `ref_jns_sertifikasi` |
| Lembaga Sertifikasi | `REF_LEMBAGA_SERTIFIKASI` | `ref_lembaga_sertifikasi` |
| Rumpun Sertifikasi/Kursus | `RUMPUN_JABATAN_SERTIFIKASIKURSU` | `ref_rumpun_sertifikasi` |
| Jenis Kompetensi | `JENIS_KOMPETENSI` | `ref_jns_kompetensi` |
| Tujuan Penilaian Kompetensi | `REF_TUJUAN_PENKOM` | `ref_tujuan_penkom` |
| Metode Penilaian Kompetensi | `REF_METODE_PENKOM` | `ref_metode_penkom` |
| Kuadran Nilai | `REF_KUADRAN_NILAI` | `ref_kuadran_nilai` |
| Perilaku dan Kinerja | `REF_KUADRAN_NILAI` | `ref_perilaku_kinerja` |
| Koefisien Angka Kredit | `REF_KOEFISIEN` | `ref_koefisien` |
| Periodik Kinerja | `REF_PERIODIK` | `ref_periodik` |
| Jenis Anak | `JENIS_ANAK` | `ref_jns_anak` |
| Jenis Dokumen Anak/Pasangan | `JENIS_DOKUMEN_ANAK_PASANGAN` | `ref_jns_dokumen_keluarga` |
| Profesi | `PROFESI_ID` | `ref_profesi` |
| Jenis Kepanitiaan | `JENIS_KEPANITIAAN` | `ref_jns_kepanitiaan` |
| Peraturan Hukuman Disiplin | `NO PP HUKDIS` | `ref_peraturan_hukdis` |
| Kategori Wasdal | `IMUT` | `ref_kategori_wasdal` |
| Kategori Detail Wasdal | `IMUT` | `ref_kategori_detail_wasdal` |
| Sub Kategori Wasdal | `IMUT` | `ref_sub_kategori_wasdal` |
| Rumpun Sub Kategori Wasdal | `IMUT` | `ref_rumpun_sub_kategori_wasdal` |
| Dokumen Layanan | `REF_DOKUMEN` | `ref_dokumen` |
| Rumpun Pendidikan | `RUMPUN_PENDIDIKAN` | `ref_rumpun_pendidikan` |

Halaman admin: `master-` + nama endpoint dengan tanda hubung, contoh `master-ref-jns-kursus`.

- [x] Data diimpor: 6.252 (29 master dan satker), lalu 487 (15 jenjang jabatan dan gabungan tempat lahir)
- [x] `KABUPATEN_ID` digabung ke `ref_lokasi` (475 ID tambahan; sebagian bernama dan berinduk sama dengan lokasi lain)
- [x] Data percobaan status pegawai (`eeeec`) dihapus

Data yang ditolak karena rujukannya tidak ada di Excel atau database:
- [ ] 202 satker: instansi tidak ada di `ref_instansi`
- [ ] 226 jabatan fungsional: sebagian besar kelompok jabatannya tidak ada
- [ ] 86 pendidikan: tingkat pendidikan `42`, `47`, `49`

Tidak dibuatkan tabel:
- `JENIS_KURSUS_ID` dan `LATIHAN_STRUKTURAL_ID`: ganda dengan `JENIS_KURSUS` dan `latihan struktural`
- `BIODATA`, `TASK`, `INDIKATOR`, `UNOR - tdk usah`, `Sheet1`, `Sheet5`: tidak diperlukan (keputusan pemilik project)

## Aturan model dan relasi (wajib diikuti)

- `id` adalah UUID buatan aplikasi. ID dari tabel referensi BKN disimpan di kolom `kode`
- Foreign key merujuk ke `kode` tabel induk (pengecualian bawaan: `ref_unor` dan `ref_sub_unit_kerja` tidak punya `kode`, jadi merujuk `id`)
- Nama kolom `ref_<tabel>_id`, diberi `comment`, dengan `relationship` di kedua sisi (`..._rel`, sisi induk `passive_deletes="all"`)
- Endpoint `read` dan `option` menyertakan nama induk (`..._nama`) dan memeriksa rujukan saat tambah/ubah
- Tabel admin menampilkan induk tebal dan info turunan kecil, seperti halaman Jabfung dan Kelas Jabatan
- Sebelum membuat master baru, baca seluruh isi sheet termasuk `META DATA` dan cocokkan nilainya dengan tabel lain

Migrasi relasi: `93c3876dd3ad` (sudah diterapkan di database lokal).

### Diputuskan tidak direlasikan (jangan ditanyakan lagi)

- `HARGA_ID -   penghargaan` dengan `Kel_Jenis_Harga`
- `REF_DOKUMEN` dengan `JENIS_RIWAYAT`
- `latihan struktural` (`eselon_level`) dengan `ESELON_ID`, juga `LATIHAN_STRUKTURAL_ID`

### Belum ditanyakan

- [ ] `ESELON_ID` kolom `jabatan_asn` dengan ASN jenis jabatan: teksnya tidak cocok

## Perlu dicek atau diputuskan

- [ ] Uji semua menu baru dan yang diubah di browser (**ditunda, diuji sekaligus nanti** — jangan diminta per tahap)
- [ ] Status pegawai (`ref_status_pegawai`) masih kosong: tidak ada sheet referensinya, menunggu daftar kode dan nama
- [ ] Rumpun jabatan JF (tab merah di Excel): **dikerjakan sendiri oleh pemilik project, jangan diubah**
- [ ] Sisa error lint admin (terutama pemakaian `any`)

## Cara menambah master baru

1. Model di `server/app/models/simpeg/master/models.py`
2. Folder endpoint di `server/app/api/v1/endpoints/simpeg/master/<nama>/` (`__init__.py`, `schema.py`, `<nama>.py`). Contoh: `ref_jns_mutasi`
3. Daftarkan router di `server/app/api/v1/endpoints/simpeg/master/__init__.py`
4. Migrasi, dari folder `server`:
   ```bash
   ./venv/bin/alembic revision --autogenerate -m "pesan"
   ./venv/bin/alembic upgrade head
   ./venv/bin/alembic check
   ```
5. Halaman admin di `admin/src/app/(main)/simpeg/master/data_source/master-ref-<nama>/`. Contoh: `master-ref-jns-mutasi`
6. Lebar kolom tabel mengikuti halaman `master-ref-keudukan-hukum`: No 5%, Act 5%, Kode 10%, sisanya untuk Nama dan kolom lain. Sel kode memakai `whitespace-nowrap` agar kode panjang (32–36 karakter) tidak terpotong
7. Daftarkan menu di `admin/src/constants/routes.js`
7b. Pilihan yang berasal dari data master memakai `BAutoComplete` (pencarian di server). `BInputSelect` hanya untuk pilihan tetap, misalnya status atau Ya/Tidak
8. Periksa, dari folder `admin`: `npx tsc --noEmit`
9. Warnai hijau di Excel: nomor di sheet `TASK` dan tab sheet referensinya (pastikan file tertutup di Excel)

Catatan: semua route `/api/v1/simpeg` sudah mewajibkan login lewat `server/app/api/v1/endpoints/simpeg/__init__.py`.

## Arti warna di sheet `TASK` dan `INDIKATOR`

| Warna | Arti |
|---|---|
| Hijau | Selesai |
| Ungu | Back-end sudah dibuat |
| Kuning emas | Model sudah dibuat |
| Merah | Ada field yang keliru |
| Oranye | Belum pasti, tidak ada di legenda `INDIKATOR` |

Warna di Excel sudah diperbarui sampai pekerjaan Tahap R.
