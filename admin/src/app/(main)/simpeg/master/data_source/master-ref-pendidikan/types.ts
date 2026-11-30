export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  ref_tk_pendidikan_id: string;
  status: boolean;
}

export interface ResponseInterface extends CreateInterface {
  ref_tk_pendidikan_nama: string | null;
  group_tk_pend_nm?: string | null;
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
  ref_tk_pendidikan_id: "",
  status: true,
  ref_tk_pendidikan_nama: null,
  created_by: "",
  created_at: "",
};
