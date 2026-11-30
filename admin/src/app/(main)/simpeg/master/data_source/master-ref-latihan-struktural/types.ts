export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  eselon_level: string | null;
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
  eselon_level: "",
  created_by: "",
  created_at: "",
};
