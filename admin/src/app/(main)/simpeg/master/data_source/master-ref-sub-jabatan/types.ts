export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  ref_kel_jabatan_id: string;
  status: boolean;
}

export interface ResponseInterface extends CreateInterface {
  ref_kel_jabatan_nama: string | null;
  ref_jns_jabatan_nama?: string | null;
  ref_rumpun_jabatan_nama?: string | null;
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
  ref_kel_jabatan_id: "",
  status: true,
  ref_kel_jabatan_nama: null,
  created_by: "",
  created_at: "",
};
