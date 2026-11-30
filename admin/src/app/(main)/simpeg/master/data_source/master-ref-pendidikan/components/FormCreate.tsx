import { Dispatch, SetStateAction } from 'react'
import BButton from '@/components/items/BButton'
import BInput from '@/components/items/BInput'

import { ResponseInterface, emptyData } from "../types"
import { useCreateMaster, useUpdateMaster } from '../hooks/crud';
import BInputSelect from '@/components/items/BInputSelect'
import { useResponseOption as useResponseOptionTkPendidikan } from "../../master-ref-tk-pendidikan/hooks/crud"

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

    const { List: listTkPendidikan } = useResponseOptionTkPendidikan("")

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
                    title='Kode Pendidikan (Id pada SIASN)'
                    placeholder='Kode Pendidikan'
                    type='text'
                    value={form.kode}
                    onChange={(value) => {
                        setItemForm('kode', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Nama Pendidikan'
                    placeholder='Nama Pendidikan'
                    type='text'
                    value={form.nama}
                    onChange={(value) => {
                        setItemForm('nama', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInputSelect
                    title='Tingkat Pendidikan'
                    datavalue={form.ref_tk_pendidikan_id}
                    options={listTkPendidikan}
                    onChange={(value) => {
                        const found = listTkPendidikan.find((item) => item.id === value)
                        setItemForm('ref_tk_pendidikan_id', found?.id ?? "")
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInputSelect
                    title='Status'
                    datavalue={String(form.status)}
                    options={listStatus}
                    onChange={(value) => {
                        setItemForm('status', value === "true")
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
