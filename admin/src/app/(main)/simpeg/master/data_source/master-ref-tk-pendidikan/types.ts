export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  group_tk_pend_nm: string;
  keterangan: string;
}

export interface ResponseInterface extends CreateInterface {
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
  group_tk_pend_nm: "",
  keterangan: "",
  created_by: "",
  created_at: "",
};
