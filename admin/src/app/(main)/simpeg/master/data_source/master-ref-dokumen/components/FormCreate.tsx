import { Dispatch, SetStateAction } from 'react'
import BButton from '@/components/items/BButton'
import BInput from '@/components/items/BInput'

import { ResponseInterface, emptyData } from "../types"
import { useCreateMaster, useUpdateMaster } from '../hooks/crud';
import BInputSelect from '@/components/items/BInputSelect'

const listMandatory = [
    { id: "true", value: "Ya" },
    { id: "false", value: "Tidak" },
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

    const setItemForm = <K extends keyof ResponseInterface>(key: K, value: ResponseInterface[K]) => {
        setForm((prev) => ({
            ...prev,
            [key]: value
        }))
    }

    const emptyForm = () => {
        setForm(emptyData)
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
                    title='Kode Dokumen Layanan (Id pada SIASN)'
                    placeholder='Kode'
                    type='text'
                    value={form.kode}
                    onChange={(value) => {
                        setItemForm('kode', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Nama Dokumen'
                    placeholder='Nama Dokumen'
                    type='text'
                    value={form.document}
                    onChange={(value) => {
                        setItemForm('document', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Nama Layanan'
                    placeholder='Nama Layanan'
                    type='text'
                    value={form.layanan_nama}
                    onChange={(value) => {
                        setItemForm('layanan_nama', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Tipe File'
                    placeholder='Tipe File'
                    type='text'
                    value={form.file_type ?? ""}
                    onChange={(value) => {
                        setItemForm('file_type', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Link Proses'
                    placeholder='Link Proses'
                    type='text'
                    value={form.link_proses ?? ""}
                    onChange={(value) => {
                        setItemForm('link_proses', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInputSelect
                    title='Wajib'
                    datavalue={form.mandatory === null ? "" : String(form.mandatory)}
                    options={listMandatory}
                    onChange={(value) => {
                        setItemForm('mandatory', value === "true" ? true : value === "false" ? false : null)
                    }}
                />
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
