import { Dispatch, SetStateAction } from 'react'
import BButton from '@/components/items/BButton'
import BInput from '@/components/items/BInput'
import BAutoComplete from '@/components/items/BAutoComplete'
import { useResponseOption as useResponseOptionJenjang } from "../../master-ref-jenjang-jabatan-fungsional/hooks/crud"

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

    const { List: listJenjang } = useResponseOptionJenjang()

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
                    title='Kode Koefisien Angka Kredit (Id pada SIASN)'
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
                    title='Nama Koefisien Angka Kredit'
                    placeholder='Nama Koefisien Angka Kredit'
                    type='text'
                    value={form.nama}
                    onChange={(value) => {
                        setItemForm('nama', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Kriteria'
                    placeholder='Kriteria'
                    type='number'
                    value={form.kriteria}
                    onChange={(value) => {
                        setItemForm('kriteria', value)
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Persentase'
                    placeholder='Persentase'
                    type='number'
                    value={form.persentase}
                    onChange={(value) => {
                        setItemForm('persentase', value)
                    }}
                />
            </div>
            <div className='pt-1'>
                <BInput
                    title='Keterangan'
                    placeholder='Keterangan'
                    type='text'
                    value={form.keterangan ?? ""}
                    onChange={(value) => {
                        setItemForm('keterangan', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BAutoComplete
                    title="Jenjang Jabatan Fungsional"
                    placeholder="Cari Jenjang..."
                    options={listJenjang}
                    getOptionLabel={(item) => item.value}
                    getOptionKey={(item) => item.id}
                    inputValue={form.jenjang_nama ?? ""}
                    onInputChange={(text) => {
                        setItemForm("jenjang_nama", text)
                    }}
                    onChange={(item) => {
                        setItemForm("jenjang", item?.id.trim() ?? "")
                    }}
                >
                    {(item) => (
                        <>
                            <span className="text-b-gray-5 font-bold">[{item.id}] - {item.value}</span>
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
