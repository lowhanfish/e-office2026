from fastapi import APIRouter
from . import (
    ref_status_pegawai,
    ref_jns_pegawai,
    ref_jns_kawin,
    ref_status_hidup,
    agama, 
    esselon, 
    ref_golongan,
    ref_jenis_instansi,
    ref_jenis_instansi_id,
    ref_instansi, 
    ref_satker, 
    ref_sub_unit_kerja,
    ref_unor,
    ref_jns_lokasi,
    ref_lokasi,
    ref_kppn,

    ref_asn_jenis_jabatan,
    ref_level_kompetensi_asn,
    ref_jenjang_jabatan,
    ref_jenjang_jabatan_fungsional,
    ref_jns_jabatan, 
    ref_jns_jabatan_umum, 
    ref_kel_jabatan, 
    ref_rumpun_jabatan, 
    ref_rumpun_jabatan_jf, 
    ref_jabfung_umum, 
    ref_jabfung, 
    ref_jabatan_struktural,
    
    ref_riwayat, 
    ref_hukdis, 

    ref_rumpun_pendidikan, 
    ref_tk_pendidikan,
    ref_pendidikan,
    ref_kpkn,

    ref_jenis_id_dokumen,
    ref_kedudukan_hukum,
    ref_taspen,
    ref_jns_mutasi,
    ref_sub_jabatan,
    ref_jns_penugasan,
    ref_jns_kp,
    ref_jns_pengadaan,
    ref_jns_pensiun,
    ref_jns_pemberhentian,
    ref_alasan_hukdis,
    ref_cltn,
    ref_kel_penghargaan,
    ref_jns_penghargaan,
    ref_skala_penghargaan,
    ref_latihan_struktural,
    ref_jns_diklat,
    ref_jns_kursus,
    ref_jns_sertifikasi,
    ref_lembaga_sertifikasi,
    ref_rumpun_sertifikasi,
    ref_jns_kompetensi,
    ref_tujuan_penkom,
    ref_metode_penkom,
    ref_kuadran_nilai,
    ref_perilaku_kinerja,
    ref_koefisien,
    ref_periodik,
    ref_jns_anak,
    ref_jns_dokumen_keluarga,
    ref_profesi,
    ref_jns_kepanitiaan,
    ref_peraturan_hukdis,
    ref_kategori_wasdal,
    ref_kategori_detail_wasdal,
    ref_sub_kategori_wasdal,
    ref_rumpun_sub_kategori_wasdal,
    ref_dokumen,

)

master_router = APIRouter()

master_router.include_router(ref_status_pegawai.router, prefix="/ref_status_pegawai")
master_router.include_router(ref_jns_pegawai.router, prefix="/ref_jns_pegawai")
master_router.include_router(ref_jns_kawin.router, prefix="/ref_jns_kawin")
master_router.include_router(ref_status_hidup.router, prefix="/ref_status_hidup")
master_router.include_router(agama.router, prefix="/agama")
master_router.include_router(esselon.router, prefix='/esselon')
master_router.include_router(ref_golongan.router, prefix="/ref_golongan")
master_router.include_router(ref_jenis_instansi.router, prefix="/ref_jenis_instansi")
master_router.include_router(ref_jenis_instansi_id.router, prefix="/ref_jenis_instansi_id")
master_router.include_router(ref_instansi.router, prefix="/ref_instansi")
master_router.include_router(ref_satker.router, prefix="/ref_satker")
master_router.include_router(ref_sub_unit_kerja.router, prefix="/ref_sub_unit_kerja")
master_router.include_router(ref_unor.router, prefix="/ref_unor")
master_router.include_router(ref_jns_lokasi.router, prefix="/ref_jns_lokasi")
master_router.include_router(ref_lokasi.router, prefix="/ref_lokasi")
master_router.include_router(ref_kppn.router, prefix="/ref_kppn")

master_router.include_router(ref_asn_jenis_jabatan.router, prefix="/ref_asn_jenis_jabatan")
master_router.include_router(ref_level_kompetensi_asn.router, prefix="/ref_level_kompetensi_asn")
master_router.include_router(ref_jenjang_jabatan.router, prefix="/ref_jenjang_jabatan")
master_router.include_router(ref_jenjang_jabatan_fungsional.router, prefix="/ref_jenjang_jabatan_fungsional")
master_router.include_router(ref_jns_jabatan.router, prefix="/ref_jns_jabatan")
master_router.include_router(ref_jns_jabatan_umum.router, prefix="/ref_jns_jabatan_umum")
master_router.include_router(ref_rumpun_jabatan.router, prefix="/ref_rumpun_jabatan")
master_router.include_router(ref_kel_jabatan.router, prefix="/ref_kel_jabatan")
master_router.include_router(ref_rumpun_jabatan_jf.router, prefix="/ref_rumpun_jabatan_jf")
master_router.include_router(ref_jabfung_umum.router, prefix="/ref_jabfung_umum")
master_router.include_router(ref_jabfung.router, prefix="/ref_jabfung")
master_router.include_router(ref_jabatan_struktural.router, prefix="/ref_jabatan_struktural")

master_router.include_router(ref_riwayat.router, prefix="/ref_riwayat")
master_router.include_router(ref_hukdis.router, prefix="/ref_hukdis")

master_router.include_router(ref_rumpun_pendidikan.router, prefix="/ref_rumpun_pendidikan")
master_router.include_router(ref_tk_pendidikan.router, prefix="/ref_tk_pendidikan")
master_router.include_router(ref_pendidikan.router, prefix="/ref_pendidikan")

master_router.include_router(ref_kpkn.router, prefix="/ref_kpkn")


master_router.include_router(ref_jenis_id_dokumen.router, prefix="/ref_jenis_id_dokumen")
master_router.include_router(ref_kedudukan_hukum.router, prefix="/ref_kedudukan_hukum")
master_router.include_router(ref_taspen.router, prefix="/ref_taspen")
master_router.include_router(ref_jns_mutasi.router, prefix="/ref_jns_mutasi")
master_router.include_router(ref_sub_jabatan.router, prefix="/ref_sub_jabatan")
master_router.include_router(ref_jns_penugasan.router, prefix="/ref_jns_penugasan")
master_router.include_router(ref_jns_kp.router, prefix="/ref_jns_kp")
master_router.include_router(ref_jns_pengadaan.router, prefix="/ref_jns_pengadaan")
master_router.include_router(ref_jns_pensiun.router, prefix="/ref_jns_pensiun")
master_router.include_router(ref_jns_pemberhentian.router, prefix="/ref_jns_pemberhentian")
master_router.include_router(ref_alasan_hukdis.router, prefix="/ref_alasan_hukdis")
master_router.include_router(ref_cltn.router, prefix="/ref_cltn")
master_router.include_router(ref_kel_penghargaan.router, prefix="/ref_kel_penghargaan")
master_router.include_router(ref_jns_penghargaan.router, prefix="/ref_jns_penghargaan")
master_router.include_router(ref_skala_penghargaan.router, prefix="/ref_skala_penghargaan")
master_router.include_router(ref_latihan_struktural.router, prefix="/ref_latihan_struktural")
master_router.include_router(ref_jns_diklat.router, prefix="/ref_jns_diklat")
master_router.include_router(ref_jns_kursus.router, prefix="/ref_jns_kursus")
master_router.include_router(ref_jns_sertifikasi.router, prefix="/ref_jns_sertifikasi")
master_router.include_router(ref_lembaga_sertifikasi.router, prefix="/ref_lembaga_sertifikasi")
master_router.include_router(ref_rumpun_sertifikasi.router, prefix="/ref_rumpun_sertifikasi")
master_router.include_router(ref_jns_kompetensi.router, prefix="/ref_jns_kompetensi")
master_router.include_router(ref_tujuan_penkom.router, prefix="/ref_tujuan_penkom")
master_router.include_router(ref_metode_penkom.router, prefix="/ref_metode_penkom")
master_router.include_router(ref_kuadran_nilai.router, prefix="/ref_kuadran_nilai")
master_router.include_router(ref_perilaku_kinerja.router, prefix="/ref_perilaku_kinerja")
master_router.include_router(ref_koefisien.router, prefix="/ref_koefisien")
master_router.include_router(ref_periodik.router, prefix="/ref_periodik")
master_router.include_router(ref_jns_anak.router, prefix="/ref_jns_anak")
master_router.include_router(ref_jns_dokumen_keluarga.router, prefix="/ref_jns_dokumen_keluarga")
master_router.include_router(ref_profesi.router, prefix="/ref_profesi")
master_router.include_router(ref_jns_kepanitiaan.router, prefix="/ref_jns_kepanitiaan")
master_router.include_router(ref_peraturan_hukdis.router, prefix="/ref_peraturan_hukdis")
master_router.include_router(ref_kategori_wasdal.router, prefix="/ref_kategori_wasdal")
master_router.include_router(ref_kategori_detail_wasdal.router, prefix="/ref_kategori_detail_wasdal")
master_router.include_router(ref_sub_kategori_wasdal.router, prefix="/ref_sub_kategori_wasdal")
master_router.include_router(ref_rumpun_sub_kategori_wasdal.router, prefix="/ref_rumpun_sub_kategori_wasdal")
master_router.include_router(ref_dokumen.router, prefix="/ref_dokumen")

