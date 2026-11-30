export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  ref_sub_kategori_wasdal_id: string;
}

export interface ResponseInterface extends CreateInterface {
  ref_sub_kategori_wasdal_nama: string | null;
  ref_kategori_detail_wasdal_nama?: string | null;
  ref_kategori_wasdal_nama?: string | null;
  created_by: string;
  created_at: string;
}

export interface ResponseListInterface {
  skip: number;
  limit: number;
  total: number;
  data: ResponseInterface[];
}

export const emptyData: ResponseInterface = {
  id: "",
  kode: "",
  nama: "",
  ref_sub_kategori_wasdal_id: "",
  ref_sub_kategori_wasdal_nama: null,
  created_by: "",
  created_at: "",
};
