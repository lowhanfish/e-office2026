import { Dispatch, SetStateAction } from 'react'

import BAutoComplete from '@/components/items/BAutoComplete'
import BButton from '@/components/items/BButton'
import BInput from '@/components/items/BInput'
import BInputSelect from '@/components/items/BInputSelect'
import { useUrlStore } from '@/store/useUrlStore'
import { useRefJnsLokasiOptions, useRefLokasiOptions, useSaveRefLokasi } from '../hooks'
import type { RefLokasiItem, SelectOption } from '../types'

interface FormCreateProps {
    setClose: Dispatch<SetStateAction<boolean>>
    isEdit: boolean
    form: RefLokasiItem
    setForm: Dispatch<SetStateAction<RefLokasiItem>>
}

const FormCreate = ({ setClose, isEdit, form, setForm }: FormCreateProps) => {
    const apiUrl = useUrlStore(state => state.URL.APP)
    const saveMutation = useSaveRefLokasi()
    const availableJnsLokasiOptions = useRefJnsLokasiOptions()
    const jnsLokasiOptions: SelectOption[] = [
        { id: '', value: 'Pilih jenis lokasi' },
        ...availableJnsLokasiOptions,
    ]
    const jenisKabupatenOptions: SelectOption[] = [
        { id: '', value: 'Bukan kabupaten/kota' },
        { id: 'KOT', value: 'Kota' },
        { id: 'KBP', value: 'Kabupaten' },
    ]
    const parentOptions = useRefLokasiOptions(form.ref_lokasi_nama ?? '')
        .filter(item => item.id !== form.id)

    const setItemForm = (key: keyof RefLokasiItem, value: string) => {
        setForm(current => ({ ...current, [key]: value }))
    }

    const submit = () => {
        const url = isEdit
            ? `${apiUrl}/api/v1/simpeg/master/ref_lokasi/update/${form.id}`
            : `${apiUrl}/api/v1/simpeg/master/ref_lokasi/create`

        saveMutation.mutate(
            { url, method: isEdit ? 'PUT' : 'POST', form },
            {
                onSuccess: () => {
                    setClose(false)
                },
            },
        )
    }

    return (
        <div className='px-5 pb-2'>
            <div className='grid grid-cols-1 lg:grid-cols-2 lg:gap-3'>
                <BInput title='Kode' placeholder='Kode lokasi' type='text' value={form.kode} onChange={value => setItemForm('kode', String(value))} />
                <BInput title='Kode Cepat' placeholder='Kode cepat' type='text' value={form.kode_cepat} onChange={value => setItemForm('kode_cepat', String(value))} />
            </div>
            <BInput title='Nama Lokasi' placeholder='Nama lokasi' type='text' value={form.nama} onChange={value => setItemForm('nama', String(value))} />
            <BInput title='Kanreg ID' placeholder='ID Kanreg' type='text' value={form.kanreg_id} onChange={value => setItemForm('kanreg_id', String(value))} />
            <div className='grid grid-cols-1 lg:grid-cols-2 lg:gap-3 pt-1'>
                <BInputSelect
                    title='Jenis Lokasi'
                    options={jnsLokasiOptions}
                    datavalue={form.ref_jns_lokasi_id}
                    onChange={value => setItemForm('ref_jns_lokasi_id', String(value))}
                />
                <BInputSelect
                    title='Jenis Kabupaten'
                    options={jenisKabupatenOptions}
                    datavalue={form.jenis_kabupaten ?? ''}
                    onChange={value => {
                        const found = jenisKabupatenOptions.find(item => item.id === value)
                        setItemForm('jenis_kabupaten', found?.id ?? '')
                    }}
                />
            </div>
            <div className='pt-1'>
                <BAutoComplete
                    title='Induk Lokasi'
                    placeholder='Cari induk lokasi (kosongkan jika tanpa induk)'
                    options={parentOptions}
                    getOptionLabel={item => item.nama}
                    getOptionKey={item => item.id}
                    filterOption={() => true}
                    inputValue={form.ref_lokasi_nama ?? ''}
                    onInputChange={text => setItemForm('ref_lokasi_nama', text)}
                    onChange={item => setItemForm('ref_lokasi_id', item?.kode ?? '')}
                >
                    {item => (
                        <>
                            <span className='text-b-gray-5 font-bold'>{item.nama}</span>
                            <span className='text-b-gray-5 text-[11px]'>{item.ref_jns_lokasi_id} - {item.kode_cepat}</span>
                        </>
                    )}
                </BAutoComplete>
            </div>

            {saveMutation.isError && (
                <p className='mt-3 text-xs text-b-red-5'>{saveMutation.error.message}</p>
            )}

            <div className='flex gap-2 justify-end mt-3 py-2 border-y border-b-gray-2'>
                <div className='w-30'>
                    <BButton
                        color={isEdit ? 'yellow' : 'blue'}
                        size='sm'
                        onClick={submit}
                        disabled={saveMutation.isPending}
                    >
                        <p className='text-b-gray-6 text-[13px]'>
                            {saveMutation.isPending ? 'Proses...' : isEdit ? 'Edit' : 'Save'}
                        </p>
                    </BButton>
                </div>
                <div className='w-30'>
                    <BButton color='red' size='sm' onClick={() => setClose(false)}>
                        <p className='text-b-gray-6 text-[13px]'>Cancel</p>
                    </BButton>
                </div>
            </div>
        </div>
    )
}

export default FormCreate
