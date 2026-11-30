export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  status: boolean;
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
  status: true,
  created_by: "",
  created_at: "",
};
