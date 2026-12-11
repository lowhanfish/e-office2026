
"use client"

import { useState } from 'react'
import BInput from '@/components/items/BInput'
import TextSeparate from '@/components/items/TextSeparate';
import BlistDocument from '@/components/items/BlistDocument';
import { BsFileTextFill, BsPersonBoundingBox } from "react-icons/bs";
import BPagination from '@/components/items/BPagination'
import BModal from '@/components/items/BModal';
import { FcBusinessman } from "react-icons/fc";

const InputData = () => {

    const [numberx, setNumberx] = useState<number | string>(0)
    const [textx, setTextx] = useState<string | number>("")
    const [open, setOpen] = useState(false);


    const [pageSelect, setPageSelect] = useState<number>(1);
    const pageLimit = 4
    const dataLength = 48

    const testClick = () => {
        console.log("hy")
    }

    return (



        <div>
            <TextSeparate title='Input / Field' />
            <div className='flex flex-col bg-linear-to-r from-b-gray-1 to-50% to-b-gray-1/40 shadow-sm rounded-[5] px-3 py-3 mt-2'>
                <div className='grid grid-cols-1 md:grid-cols-12 gap-x-5 gap-y-1 w-full'>
                    <div className='col-span-6 '>
                        <BInput
                            title='Sub Unit Kerja'
                            placeholder='Ex : Dinas Komunikasi Informatika dan Persandian'
                            type='text'
                            value={textx}
                            onChange={(value) => {
                                setTextx(value)
                            }}
                        />
                    </div>
                    <div className='col-span-6 '>
                        <BInput
                            title='Cari Pegawai'
                            placeholder='Ex : Hasbar Jaya'
                            type='text'
                            value={textx}
                            onChange={(value) => {
                                setTextx(value)
                            }}
                        />
                    </div>

                </div>
            </div>



            <div className='flex flex-col bg-linear-to-r from-b-gray-1 to-50% to-b-gray-1/40 shadow-sm rounded-[5] px-3 py-3 mt-2'>

                <div>
                    <div className='grid w-full'>
                        <div className='grid grid-cols-12 gap-2 md:gap-2'>
                            {
                                [...Array(4)].map((_, index) => (
                                    <div key={index} className='col-span-12 md:col-span-6 w-full'>
                                        <BlistDocument
                                            icon={
                                                <BsPersonBoundingBox className='text-[40px] text-b-gray-4' />
                                                // <FcBusinessman className='text-[50px] text-b-gray-4' />
                                            }
                                            title={`Dinas Komunikasi Informatika dan Persandian ${index + 1}`}
                                            subtitle='Kiken Sukma Batara, S.Si.,MT'
                                            stamp="NIP. 198511202014061001"
                                            onClick={() =>
                                                setOpen(true)
                                            }
                                        />
                                    </div>
                                ))
                            }
                        </div>
                    </div>
                </div>

                <BModal title='Configuration' openModal={open} setOpenModal={setOpen} size='xs'>
                    <div className='flex flex-col gap-2 p-4'>
                        <button className='bg-b-blue-4 hover:bg-b-blue-5/70 cursor-pointer flex gap-2 justify-center items-center text-[12px] p-1.5 rounded-md shadow-md'>
                            Detail
                        </button>
                        <button className='bg-b-yellow-4 hover:bg-b-yellow-5/70 cursor-pointer flex gap-2 justify-center items-center text-[12px] p-1.5 rounded-md shadow-md'>
                            Edit
                        </button>
                        <button className='bg-b-red-4 hover:bg-b-red-5/70 cursor-pointer flex gap-2 justify-center items-center text-[12px] p-1.5 rounded-md shadow-md'>
                            Delete
                        </button>
                    </div>
                </BModal>


            </div>

            <div className='flex flex-col bg-linear-to-r from-b-gray-1 to-50% to-b-gray-1/40 shadow-sm rounded-[5] px-3 py-3 mt-2'>
                <div className='grid grid-cols-1 md:grid-cols-12 gap-x-5 gap-y-10 w-full'>

                    <div className='col-span-1 md:col-span-12 flex flex-wrap items-center gap-3'>
                        <BPagination
                            pageSelect={pageSelect}
                            setPageSelect={setPageSelect}
                            pageLimit={pageLimit}
                            pageShow={pageLimit}
                            dataLength={dataLength}
                            onClick={testClick}
                        />
                    </div>
                </div>
            </div>


        </div>

    )
}

export default InputData


