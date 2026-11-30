export interface CreateInterface {
  kode: string;
  nama: string;
  kode_cepat: string;
  ref_esselon_id: string | null;
  ref_unor_id: string | null;
  status: boolean;
}

export interface ResponseInterface extends CreateInterface {
  id: string;
  ref_esselon_nama: string | null;
  ref_unor_nama: string | null;
  ref_unor_parent_nama: string | null;
  sub_unit_kerja_nama: string | null;
  created_by: string;
  created_at: string;
}

export interface ResponseListInterface {
  skip: number;
  limit: number;
  total: number;
  data: ResponseInterface[];
}
