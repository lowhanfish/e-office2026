# Planning Master Referensi SIMPEG

> Baca file ini setiap memulai sesi baru, dan perbarui setiap ada pekerjaan yang selesai.

Terakhir diperbarui: 29 November 2026
Sumber data referensi: `ref/tabref_BKN_referensi BKN.xlsx`

## Ringkasan

| Tahap | Pekerjaan | Status |
|---|---|---|
| 1 | CRUD master dasar (server + admin) | Selesai, **belum diuji di browser** |
| A | Master kecil untuk riwayat | Selesai, **belum diuji di browser** |
| R | Field bertanda `ref` di sheet `TASK` (**prioritas**) | 34 dari 35 selesai, KTUA jadi PR |
| B | Skrip impor data Excel ke database | **Berikutnya** (disarankan) |
| D | Master Kanreg | Tertunda, menunggu data |
| E | Sisa master dari Excel | Belum |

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

## Tahap B: impor data

- [ ] Skrip impor dari Excel ke database (data referensi belum diimpor oleh skrip apa pun dari pekerjaan ini)
- Urutan harus mengikuti ketergantungan, contoh: kelompok jabatan sebelum sub jabatan (2.521 baris), tingkat pendidikan sebelum pendidikan

## Tahap D: menunggu data

- [ ] Kanreg (`kanregId`): tabel nama Kanreg tidak ditemukan di Excel

## Tahap E: sisa master

- [ ] Rumpun pendidikan: server ada, halaman admin belum
- [ ] Dokumen (`REF_DOKUMEN`): model saja; kolom `link_proses` dan `mandatory` belum ada
- [ ] Alasan hukuman disiplin (`ALASAN_HUKUMAN_DISIPLIN`)
- [ ] Cuti (`CLTN_ID - cuti`)
- [ ] Penghargaan: `HARGA_ID -   penghargaan`, `Kel_Jenis_Harga`, `Skala_Harga`
- [ ] Diklat: `LATIHAN_STRUKTURAL_ID`, `jenis diklat`, `JENIS_KURSUS_ID`
- [ ] Sertifikasi: `JENIS_SERTIFIKASI`, `REF_LEMBAGA_SERTIFIKASI`, `RUMPUN_JABATAN_SERTIFIKASIKURSU`
- [ ] Kompetensi dan kinerja: `JENIS_KOMPETENSI`, `REF_TUJUAN_PENKOM`, `REF_METODE_PENKOM`, `REF_KUADRAN_NILAI`, `REF_KOEFISIEN`, `REF_PERIODIK`
- [ ] Keluarga: `JENIS_ANAK`, `JENIS_DOKUMEN_ANAK_PASANGAN`
- [ ] Lainnya: `PROFESI_ID`, `JENIS_KEPANITIAAN`, `NO PP HUKDIS`, `IMUT`

## Perlu dicek atau diputuskan

- [ ] Uji semua menu baru dan yang diubah di browser (**ditunda, diuji sekaligus nanti** — jangan diminta per tahap)
- [ ] Status kawin: `Sheet5` (4 pilihan) berbeda arti kode dengan `JENIS_KAWIN_ID`
- [ ] Rumpun jabatan JF ditandai merah di Excel ("terdapat kekeliruan dalam field")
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
6. Daftarkan menu di `admin/src/constants/routes.js`
7. Periksa, dari folder `admin`: `npx tsc --noEmit`
8. Warnai hijau di Excel: nomor di sheet `TASK` dan tab sheet referensinya (pastikan file tertutup di Excel)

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
