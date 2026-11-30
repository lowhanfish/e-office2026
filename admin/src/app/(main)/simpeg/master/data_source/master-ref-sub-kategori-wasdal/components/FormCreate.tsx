import { Dispatch, SetStateAction } from 'react'
import BButton from '@/components/items/BButton'
import BInput from '@/components/items/BInput'
import BAutoComplete from '@/components/items/BAutoComplete'

import { ResponseInterface, emptyData } from "../types"
import { useCreateMaster, useUpdateMaster } from '../hooks/crud';
import { useResponseOption as useResponseOptionRefKategoriDetailWasdal } from "../../master-ref-kategori-detail-wasdal/hooks/crud"


interface FormCreateProps {
    setClose: Dispatch<SetStateAction<boolean>>,
    isEdit: boolean,
    form: ResponseInterface,
    setForm: Dispatch<SetStateAction<ResponseInterface>>
}

const FormAdd = ({ setClose, isEdit, form, setForm }: FormCreateProps) => {

    const createMaster = useCreateMaster()
    const updateMaster = useUpdateMaster()

    const { List: listRefKategoriDetailWasdal } = useResponseOptionRefKategoriDetailWasdal(form.ref_kategori_detail_wasdal_nama ?? "")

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
                    title='Kode Sub Kategori Wasdal (Id pada SIASN)'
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
                    title='Nama Sub Kategori Wasdal'
                    placeholder='Nama Sub Kategori Wasdal'
                    type='text'
                    value={form.nama}
                    onChange={(value) => {
                        setItemForm('nama', String(value))
                    }}
                />
            </div>
            <div className='pt-1'>
                <BAutoComplete
                    title="Kategori Detail"
                    placeholder="Cari Kategori Detail..."
                    options={listRefKategoriDetailWasdal}
                    getOptionLabel={(item) => item.value}
                    getOptionKey={(item) => item.id}
                    filterOption={() => true}
                    inputValue={form.ref_kategori_detail_wasdal_nama ?? ""}
                    onInputChange={(text) => {
                        setItemForm("ref_kategori_detail_wasdal_nama", text)
                    }}
                    onChange={(item) => {
                        setItemForm("ref_kategori_detail_wasdal_id", item?.id ?? "")
                    }}
                >
                    {(item) => (
                        <>
                            <span className="text-b-gray-5 font-bold">{item.value}</span>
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
