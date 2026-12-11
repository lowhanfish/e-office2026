import { BsFillHouseFill, BsGrid, BsBuildings, BsGear } from "react-icons/bs";

const routex = [
    {
        title : "Home",
        path:"/simpeg/home",
        icon : <BsFillHouseFill />,
        children : []
    },
    {
        title : "Profile",
        path:"/",
        icon : <BsBuildings />,
        children : []
    },
    {
        title : "Riwayat Pegawai",
        path:"/",
        icon : <BsGrid />,
        children : [
            {
                title : "Biodata Pegawai",
                path:"/simpeg/riwayat/biodata",
                children : []
            },
            {
                title : "Riwayat Jabatan",
                path:"/simpeg/riwayat/jabatan",
                children : []
            },
            {
                title : "Riwayat Keluarga",
                path:"/simpeg/riwayat/keluarga",
                children : []
            },
            {
                title : "Riwayat Organisasi",
                path:"/simpeg/riwayat/organisasi",
                children : []
            },
            {
                title : "Riwayat Pendidikan",
                path:"/simpeg/riwayat/pendidikan",
                children : []
            },
            {
                title : "Riwayat Diklat Struktural",
                path:"/simpeg/riwayat/diklat_struktural",
                children : []
            },
            {
                title : "Riwayat Profesi",
                path:"/simpeg/riwayat/profesi",
                children : []
            },
            {
                title : "Riwayat Sertifikasi",
                path:"/simpeg/riwayat/sertifikasi",
                children : []
            },
            {
                title : "Riwayat Pangkat/Gol",
                path:"/simpeg/riwayat/pangkat_gol",
                children : []
            },
            
        ]
    },
    {
        title : "Monitoring",
        path:"/",
        icon : <BsBuildings />,
        children : [
            {
                title : "Daftar Urut Kepangkatan",
                path:"/",
                children : []
            },
            {
                title : "Struktur Organisasi",
                path:"/",
                children : []
            },
        ]
    },
    
    {
        title : "Data Mastering",
        path:"/",
        icon : <BsGear />,
        children : [
            {
                title : "Access Management",
                path:"/",
                children : [
                    {
                        title : "Route List",
                        path:"/simpeg/master/access_management/route_list",
                        children : []
                    },
                    {
                        title : "Group Role Database",
                        path:"/simpeg/master/access_management/group_role_database",
                        children : []
                    },
                    {
                        title : "Group Role Management",
                        path:"/simpeg/master/access_management/group_role_management",
                        children : []
                    },
                    {
                        title : "User Authorization",
                        path:"/simpeg/master/access_management/user_authorization",
                        children : []
                    },
                    {
                        title : "User Register",
                        path:"/simpeg/master/access_management/user_register",
                        children : []
                    },
                ]
            },
            {
                title : "Template Management",
                path:"/",
                children : [
                    {
                        title : "Component Template",
                        path:"/simpeg/master/template_management/component_template",
                        children : []
                    },
                    {
                        title : "Example Template",
                        path:"/simpeg/master/template_management/example_template",
                        children : []
                    },
                    {
                        title : "Example Template Admin",
                        path:"/simpeg/master/template_management/master-template",
                        children : []
                    },
                ]
            },
            {
                title : "Data Source",
                path:"/",
                children : [
                    {
                        title : "Master Jenis Riwayat",
                        path:"/simpeg/master/data_source/master-jenis-riwayat",
                        children : []
                    },
                    {
                        title : "Master Jenis Pegawai",
                        path:"/simpeg/master/data_source/master-jenis-pegawai",
                        children : []
                    },
                    {
                        title : "Master Referensi Status Pegawai",
                        path:"/simpeg/master/data_source/master-ref-status-pegawai",
                        children : []
                    },
                    {
                        title : "Master Status Hidup",
                        path:"/simpeg/master/data_source/master-status-hidup",
                        children : []
                    },
                    {
                        title : "Master Agama",
                        path:"/simpeg/master/data_source/master-agama",
                        children : []
                    },
                    {
                        title : "Master Esselon",
                        path:"/simpeg/master/data_source/master-esselon",
                        children : []
                    },
                    {
                        title : "Master Jenis Kawin",
                        path:"/simpeg/master/data_source/master-jenis-kawin",
                        children : []
                    },
                    {
                        title : "Master Jenis Instansi",
                        path:"/simpeg/master/data_source/master-jenis-instansi",
                        children : []
                    },
                    {
                        title : "Master Jenis Instansi Id",
                        path:"/simpeg/master/data_source/master-jenis-instansi-id",
                        children : []
                    },
                    {
                        title : "Master Instansi",
                        path:"/simpeg/master/data_source/master-instansi",
                        children : []
                    },
                    {
                        title : "Master Satker",
                        path:"/simpeg/master/data_source/master-satker",
                        children : []
                    },
                    {
                        title : "Master Sub-Unit Kerja",
                        path:"/simpeg/master/data_source/master-ref-sub-unit-kerja",
                        children : []
                    },
                    {
                        title : "Master Referensi Unor",
                        path:"/simpeg/master/data_source/master-ref-unor",
                        children : []
                    },
                    {
                        title : "Master Jenis Lokasi",
                        path:"/simpeg/master/data_source/master-jns-lokasi",
                        children : []
                    },
                    {
                        title : "Master Referensi Lokasi",
                        path:"/simpeg/master/data_source/master-ref-lokasi",
                        children : []
                    },
                    {
                        title : "Master Jenis Jabatan",
                        path:"/simpeg/master/data_source/master-jenis-jabatan",
                        children : []
                    },
                    {
                        title : "Master Referensi ASN Jenis Jabatan",
                        path:"/simpeg/master/data_source/master-ref-asn-jenis-jabatan",
                        children : []
                    },
                    {
                        title : "Master Referensi Level Kompetensi ASN",
                        path:"/simpeg/master/data_source/master-ref-level-kompetensi-asn",
                        children : []
                    },
                    {
                        title : "Master Referensi Jenjang Jabatan",
                        path:"/simpeg/master/data_source/master-ref-jenjang-jabatan",
                        children : []
                    },
                    {
                        title : "Master Referensi Jenjang Jabatan Fungsional",
                        path:"/simpeg/master/data_source/master-ref-jenjang-jabatan-fungsional",
                        children : []
                    },
                    {
                        title : "Master Referensi Jenis Jabatan Umum",
                        path:"/simpeg/master/data_source/master-jenis-jabatan-umum",
                        children : []
                    },
                    {
                        title : "Master Referensi Rumpun Jabatan",
                        path:"/simpeg/master/data_source/master-ref-rumpun-jabatan",
                        children : []
                    },
                    {
                        title : "Master Referensi Rumpun Jabatan JF",
                        path:"/simpeg/master/data_source/master-ref-rumpun-jabatan-jf",
                        children : []
                    },
                    {
                        title : "Master Referensi Jabfung",
                        path:"/simpeg/master/data_source/master-ref-jabfung",
                        children : []
                    },
                    {
                        title : "Master Referensi Jabfung Umum",
                        path:"/simpeg/master/data_source/master-ref-jabfung-umum",
                        children : []
                    },
                    {
                        title : "Master Referensi Jabatan Struktural",
                        path:"/simpeg/master/data_source/master-ref-jabatan-struktural",
                        children : []
                    },
                    {
                        title : "Master Kelas Jabatan",
                        path:"/simpeg/master/data_source/master-kel-jabatan",
                        children : []
                    },
                    {
                        title : "Master Referensi Sub Jabatan",
                        path:"/simpeg/master/data_source/master-ref-sub-jabatan",
                        children : []
                    },
                    {
                        title : "Master Golongan",
                        path:"/simpeg/master/data_source/master-golongan",
                        children : []
                    },
                    {
                        title : "Master Jenis ID Dokumen",
                        path:"/simpeg/master/data_source/master-jenis-id-dokumen",
                        children : []
                    },
                    {
                        title : "Master Referensi Kedudukan Hukum",
                        path:"/simpeg/master/data_source/master-ref-keudukan-hukum",
                        children : []
                    },
                    {
                        title : "Master Referensi Taspen",
                        path:"/simpeg/master/data_source/master-ref-taspen",
                        children : []
                    },
                    {
                        title : "Master Referensi Jenis Mutasi",
                        path:"/simpeg/master/data_source/master-ref-jns-mutasi",
                        children : []
                    },
                    {
                        title : "Master Referensi KPKN",
                        path:"/simpeg/master/data_source/master-ref-kpkn",
                        children : []
                    },
                    {
                        title : "Master Referensi KPPN",
                        path:"/simpeg/master/data_source/master-ref-kppn",
                        children : []
                    },
                    {
                        title : "Master Referensi Tingkat Pendidikan",
                        path:"/simpeg/master/data_source/master-ref-tk-pendidikan",
                        children : []
                    },
                    {
                        title : "Master Referensi Pendidikan",
                        path:"/simpeg/master/data_source/master-ref-pendidikan",
                        children : []
                    },
                    {
                        title : "Master Jenis Penugasan",
                        path:"/simpeg/master/data_source/master-ref-jns-penugasan",
                        children : []
                    },
                    {
                        title : "Master Jenis Kenaikan Pangkat",
                        path:"/simpeg/master/data_source/master-ref-jns-kp",
                        children : []
                    },
                    {
                        title : "Master Jenis Pengadaan",
                        path:"/simpeg/master/data_source/master-ref-jns-pengadaan",
                        children : []
                    },
                    {
                        title : "Master Jenis Pensiun",
                        path:"/simpeg/master/data_source/master-ref-jns-pensiun",
                        children : []
                    },
                    {
                        title : "Master Jenis Pemberhentian",
                        path:"/simpeg/master/data_source/master-ref-jns-pemberhentian",
                        children : []
                    },
                    {
                        title : "Master Jenis Hukuman Disiplin",
                        path:"/simpeg/master/data_source/master-ref-hukdis",
                        children : []
                    },
                    {
                        title : "Master Alasan Hukuman Disiplin",
                        path:"/simpeg/master/data_source/master-ref-alasan-hukdis",
                        children : []
                    },
                    {
                        title : "Master Jenis Cuti (CLTN)",
                        path:"/simpeg/master/data_source/master-ref-cltn",
                        children : []
                    },
                    {
                        title : "Master Kelompok Penghargaan",
                        path:"/simpeg/master/data_source/master-ref-kel-penghargaan",
                        children : []
                    },
                    {
                        title : "Master Jenis Penghargaan",
                        path:"/simpeg/master/data_source/master-ref-jns-penghargaan",
                        children : []
                    },
                    {
                        title : "Master Skala Penghargaan",
                        path:"/simpeg/master/data_source/master-ref-skala-penghargaan",
                        children : []
                    },
                    {
                        title : "Master Latihan Struktural",
                        path:"/simpeg/master/data_source/master-ref-latihan-struktural",
                        children : []
                    },
                    {
                        title : "Master Jenis Diklat",
                        path:"/simpeg/master/data_source/master-ref-jns-diklat",
                        children : []
                    },
                    {
                        title : "Master Jenis Kursus",
                        path:"/simpeg/master/data_source/master-ref-jns-kursus",
                        children : []
                    },
                    {
                        title : "Master Jenis Sertifikasi",
                        path:"/simpeg/master/data_source/master-ref-jns-sertifikasi",
                        children : []
                    },
                    {
                        title : "Master Lembaga Sertifikasi",
                        path:"/simpeg/master/data_source/master-ref-lembaga-sertifikasi",
                        children : []
                    },
                    {
                        title : "Master Rumpun Sertifikasi/Kursus",
                        path:"/simpeg/master/data_source/master-ref-rumpun-sertifikasi",
                        children : []
                    },
                    {
                        title : "Master Jenis Kompetensi",
                        path:"/simpeg/master/data_source/master-ref-jns-kompetensi",
                        children : []
                    },
                    {
                        title : "Master Tujuan Penilaian Kompetensi",
                        path:"/simpeg/master/data_source/master-ref-tujuan-penkom",
                        children : []
                    },
                    {
                        title : "Master Metode Penilaian Kompetensi",
                        path:"/simpeg/master/data_source/master-ref-metode-penkom",
                        children : []
                    },
                    {
                        title : "Master Kuadran Nilai",
                        path:"/simpeg/master/data_source/master-ref-kuadran-nilai",
                        children : []
                    },
                    {
                        title : "Master Perilaku dan Kinerja",
                        path:"/simpeg/master/data_source/master-ref-perilaku-kinerja",
                        children : []
                    },
                    {
                        title : "Master Koefisien Angka Kredit",
                        path:"/simpeg/master/data_source/master-ref-koefisien",
                        children : []
                    },
                    {
                        title : "Master Periodik Kinerja",
                        path:"/simpeg/master/data_source/master-ref-periodik",
                        children : []
                    },
                    {
                        title : "Master Jenis Anak",
                        path:"/simpeg/master/data_source/master-ref-jns-anak",
                        children : []
                    },
                    {
                        title : "Master Jenis Dokumen Anak/Pasangan",
                        path:"/simpeg/master/data_source/master-ref-jns-dokumen-keluarga",
                        children : []
                    },
                    {
                        title : "Master Profesi",
                        path:"/simpeg/master/data_source/master-ref-profesi",
                        children : []
                    },
                    {
                        title : "Master Jenis Kepanitiaan",
                        path:"/simpeg/master/data_source/master-ref-jns-kepanitiaan",
                        children : []
                    },
                    {
                        title : "Master Peraturan Hukuman Disiplin",
                        path:"/simpeg/master/data_source/master-ref-peraturan-hukdis",
                        children : []
                    },
                    {
                        title : "Master Kategori Wasdal",
                        path:"/simpeg/master/data_source/master-ref-kategori-wasdal",
                        children : []
                    },
                    {
                        title : "Master Kategori Detail Wasdal",
                        path:"/simpeg/master/data_source/master-ref-kategori-detail-wasdal",
                        children : []
                    },
                    {
                        title : "Master Sub Kategori Wasdal",
                        path:"/simpeg/master/data_source/master-ref-sub-kategori-wasdal",
                        children : []
                    },
                    {
                        title : "Master Rumpun Sub Kategori Wasdal",
                        path:"/simpeg/master/data_source/master-ref-rumpun-sub-kategori-wasdal",
                        children : []
                    },
                    {
                        title : "Master Dokumen Layanan",
                        path:"/simpeg/master/data_source/master-ref-dokumen",
                        children : []
                    },
                    {
                        title : "Master Rumpun Pendidikan",
                        path:"/simpeg/master/data_source/master-ref-rumpun-pendidikan",
                        children : []
                    },
                   
                ]
            },
        ]
    },



]


export default routex;
