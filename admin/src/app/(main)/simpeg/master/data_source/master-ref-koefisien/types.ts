export interface CreateInterface {
  id: string;
  kode: string;
  nama: string;
  kriteria: number | string;
  persentase: number | string;
  keterangan: string | null;
  jenjang: string | null;
}

export interface ResponseInterface extends CreateInterface {
  jenjang_nama?: string | null;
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
  kriteria: "",
  persentase: "",
  keterangan: "",
  jenjang: "",
  created_by: "",
  created_at: "",
};
