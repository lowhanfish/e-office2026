"use client"

import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'

import { fetchData } from '@/lib/api_secure'
import { useUrlStore } from '@/store/useUrlStore'
import type {
    RefJnsLokasiList,
    RefLokasiItem,
    RefLokasiList,
    SelectOption,
} from './types'

const queryKey = ['ref_lokasi'] as const

const normalize = (item: RefLokasiItem): RefLokasiItem => ({
    ...item,
    kode: item.kode ?? '',
    nama: item.nama ?? '',
    kanreg_id: item.kanreg_id ?? '',
    kode_cepat: item.kode_cepat ?? '',
    ref_jns_lokasi_id: item.ref_jns_lokasi_id ?? '',
})

export const useRefLokasiList = (page: number, limit: number, search: string) => {
    const apiUrl = useUrlStore(state => state.URL.APP)

    return useQuery({
        queryKey: [...queryKey, 'list', page, limit, search],
        queryFn: async () => {
            const response = await fetchData<RefLokasiList>(
                `${apiUrl}/api/v1/simpeg/master/ref_lokasi/read?skip=${(page - 1) * limit}&limit=${limit}&search=${encodeURIComponent(search)}`,
            )

            return { ...response, data: response.data.map(normalize) }
        },
    })
}

// pilihan lokasi induk, dicari di server karena datanya puluhan ribu baris
export const useRefLokasiOptions = (search: string) => {
    const apiUrl = useUrlStore(state => state.URL.APP)
    const { data } = useQuery({
        queryKey: [...queryKey, 'option', search],
        queryFn: () => fetchData<RefLokasiItem[]>(
            `${apiUrl}/api/v1/simpeg/master/ref_lokasi/option?limit=20&search=${encodeURIComponent(search)}`,
        ),
    })

    return data ?? []
}

export const useRefJnsLokasiOptions = () => {
    const apiUrl = useUrlStore(state => state.URL.APP)
    const { data } = useQuery({
        queryKey: ['ref_jns_lokasi', 'options'],
        queryFn: () => fetchData<RefJnsLokasiList>(
            `${apiUrl}/api/v1/simpeg/master/ref_jns_lokasi/read?skip=0&limit=1000`,
        ),
    })

    return (data?.data ?? []).map<SelectOption>(item => ({
        id: item.kode,
        value: `${item.kode} - ${item.nama}`,
    }))
}

export const useSaveRefLokasi = () => {
    const queryClient = useQueryClient()

    return useMutation({
        mutationFn: ({ url, method, form }: {
            url: string
            method: 'POST' | 'PUT'
            form: RefLokasiItem
        }) => fetchData<RefLokasiItem>(url, {
            method,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                kode: form.kode,
                nama: form.nama,
                kanreg_id: form.kanreg_id || null,
                ref_lokasi_id: form.ref_lokasi_id || null,
                kode_cepat: form.kode_cepat || null,
                ref_jns_lokasi_id: form.ref_jns_lokasi_id,
                jenis_kabupaten: form.jenis_kabupaten || null,
            }),
        }),
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey })
        },
    })
}

export const useDeleteRefLokasi = () => {
    const apiUrl = useUrlStore(state => state.URL.APP)
    const queryClient = useQueryClient()

    return useMutation({
        mutationFn: (id: string) => fetchData(
            `${apiUrl}/api/v1/simpeg/master/ref_lokasi/delete/${id}`,
            { method: 'DELETE' },
        ),
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey })
        },
    })
}
