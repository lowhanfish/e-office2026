export interface CreateInterface {
  id: string;
  kode: string;
  document: string;
  layanan_nama: string;
  file_type: string | null;
  link_proses: string | null;
  mandatory: boolean | null;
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
  document: "",
  layanan_nama: "",
  file_type: "",
  link_proses: "",
  mandatory: null,
  created_by: "",
  created_at: "",
};
