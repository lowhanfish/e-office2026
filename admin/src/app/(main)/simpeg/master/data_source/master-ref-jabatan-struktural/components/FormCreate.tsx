import { Dispatch, SetStateAction } from 'react'
import BButton from '@/components/items/BButton'
import BInput from '@/components/items/BInput'
import BInputSelect from '@/components/items/BInputSelect'

import { ResponseInterface } from "../types"
import { useCreateMaster, useUpdateMaster } from '../hooks/crud';


import { useResponseOption as useResponseOptionUnor } from "../../master-ref-unor/hooks/crud"
import { useResponseList as useResponseListEsselon } from "../../master-esselon/hooks/crud"

import BAutoComplete from '@/components/items/BAutoComplete'

const listStatus = [
    { id: "true", value: "Aktif" },
    { id: "false", value: "Tidak Aktif" },
]

interface FormCreateProps {
    setClose: Dispatch<SetStateAction<boolean>>,
    isEdit: boolean,
    form: ResponseInterface,
    setForm: Dispatch<SetStateAction<ResponseInterface>>
}

const FormAdd = ({ setClose, isEdit, form, setForm }: FormCreateProps) => {

    const createMaster = useCreateMaster()
    const updateMaster = useUpdateMaster()

    const { List: listUnor } = useResponseOptionUnor(form.ref_unor_nama ?? "")
    const { List: dataEsselon } = useResponseListEsselon(1, 100, form.ref_esselon_nama ?? "")
    const listEsselon = (dataEsselon?.data ?? []).map((item) => ({
        id: item.kode,
        value: item.nama,
        sub_value: `Kode ${item.kode}`
    }))

    const setItemForm = <K extends keyof ResponseInterface>(key: K, value: ResponseInterface[K]) => {
        setForm((prev) => ({
            ...prev,
            [key]: value
        }))
    }

    const emptyForm = () => {
        setForm({
            id: '',
            kode: '',
            nama: '',
            kode_cepat: '',
            ref_esselon_id: null,
            ref_unor_id: null,
            status: true,
            ref_esselon_nama: null,
            ref_unor_nama: null,
            ref_unor_parent_nama: null,
            sub_unit_kerja_nama: null,
            created_by: "",
            created_at: "",
        })
        setClose(false)
    }

    const submit = () => {
        if (isEdit) {
            updateMaster.mutate({
                body: form,
                id: form.id
            })
            setClose(false)
        } else {
            createMaster.mutate(form);
            setClose(false)
        }
    }

    return (
        <div className='px-5 pb-2'>
            <div className='pt-1'>
                <BInput
                    title='Kode Jabatan Struktural (Id pada SIASN)'
                    placeholder='Kode Jabatan Struktural'
                    type='text'
                    value={form.kode}
                    onChange={(value) => {
                        setItemForm('kode', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Nama Ref Jabatan Struktural'
                    placeholder='Nama Ref Jabatan Struktural'
                    type='text'
                    value={form.nama}
                    onChange={(value) => {
                        setItemForm('nama', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Kode Cepat'
                    placeholder='Kode Cepat'
                    type='text'
                    value={form.kode_cepat}
                    onChange={(value) => {
                        setItemForm('kode_cepat', String(value))
                    }}
                />
            </div>
            <div className='pt-1 flex gap-2'>
                <BInputSelect
                    title='Status'
                    datavalue={String(form.status)}
                    options={listStatus}
                    onChange={(value) => {
                        setItemForm('status', value === "true")
                    }}
                />

            </div>

            <div className='pt-1'>
                <BAutoComplete
                    title="Eselon"
                    placeholder="Cari Eselon..."
                    options={listEsselon}
                    getOptionLabel={(item) => item.value}
                    getOptionKey={(item) => item.id}
                    filterOption={() => true}
                    inputValue={form.ref_esselon_nama ?? ""}
                    onInputChange={(text) => {
                        setItemForm("ref_esselon_nama", text)
                    }}
                    onChange={(item) => {
                        setItemForm("ref_esselon_id", item?.id ?? null)
                    }}
                >
                    {(item) => (
                        <>
                            <span className="text-b-gray-5 font-bold">{item.value}</span>
                            <span className="text-b-gray-5 text-[11px]">{item.sub_value}</span>
                        </>
                    )}
                </BAutoComplete>
            </div>

            <div className='pt-1'>
                <BAutoComplete
                    title="Unit Organisasi (Unor)"
                    placeholder="Cari Unor..."
                    options={listUnor}
                    getOptionLabel={(item) => item.value}
                    getOptionKey={(item) => item.id}
                    inputValue={form.ref_unor_nama ?? ""}
                    onInputChange={(text) => {
                        setItemForm("ref_unor_nama", text)
                    }}
                    onChange={(item) => {
                        setItemForm("ref_unor_id", item?.id ?? null)
                    }}
                >
                    {(item) => (
                        <>
                            <span className="text-b-gray-5 font-bold">{item.value}</span>
                            <span className="text-b-gray-5 text-[11px]">{item.sub_value}</span>
                        </>
                    )}
                </BAutoComplete>
            </div>



            <div className='flex gap-2 justify-end mt-3 py-2 border-y border-b-gray-2'>
                <div className='w-30'>
                    {
                        isEdit ? (
                            <BButton
                                color='yellow'
                                size='sm'
                                onClick={submit}
                            >
                                <p className='text-b-gray-6 text-[13px]'>Edit</p>
                            </BButton>
                        ) : (
                            <BButton
                                color='blue'
                                size='sm'
                                onClick={submit}
                            >
                                <p className='text-b-gray-6 text-[13px]'>Save</p>
                            </BButton>
                        )
                    }

                </div>
                <div className='w-30'>
                    <BButton
                        color='red'
                        size='sm'
                        onClick={() => { setClose(false); emptyForm() }}
                    >
                        <p className='text-b-gray-6 text-[13px]'>Cancel</p>
                    </BButton>
                </div>
            </div>

        </div>
    )
}

export default FormAdd
