export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  jenis_tingkat_hukuman_id: string | null;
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
  jenis_tingkat_hukuman_id: null,
  created_by: "",
  created_at: "",
};
