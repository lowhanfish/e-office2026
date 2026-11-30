import { Dispatch, SetStateAction } from 'react'
import BButton from '@/components/items/BButton'
import BInput from '@/components/items/BInput'

import { ResponseInterface, emptyData } from "../types"
import { useCreateMaster, useUpdateMaster } from '../hooks/crud';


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
                    title='Kode Tingkat Pendidikan (Id pada SIASN)'
                    placeholder='Contoh: 15'
                    type='text'
                    value={form.kode}
                    onChange={(value) => {
                        setItemForm('kode', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Nama Tingkat Pendidikan'
                    placeholder='Nama Tingkat Pendidikan'
                    type='text'
                    value={form.nama}
                    onChange={(value) => {
                        setItemForm('nama', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Group Tingkat Pendidikan'
                    placeholder='Contoh: SD/MI'
                    type='text'
                    value={form.group_tk_pend_nm}
                    onChange={(value) => {
                        setItemForm('group_tk_pend_nm', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Keterangan'
                    placeholder='Keterangan'
                    type='text'
                    value={form.keterangan}
                    onChange={(value) => {
                        setItemForm('keterangan', String(value))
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
