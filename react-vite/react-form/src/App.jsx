import { useState } from 'react'
import { useForm } from "react-hook-form"

import './App.css'

function App() {
 const {
    register,
    handleSubmit,
    watch,
    formState: { errors,isSubmitting },
  } = useForm()
  async function onSubmit(data) {
    await new Promise ((resolve)=> setTimeout(resolve,1000))
    console.log("submitting the form",data)
  }

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <div>
        <lable>First Name</lable>
        <input  className={errors.firstName ? 'err-block':""}
        {...register("firstName",{ required: true, maxLength: 20,minLength:{value:3,message:'Min length of name 3'} ,
          pattern:{value:  /^[A-Za-z]+$/i,message:"last name is not as pre the rules"
          }})}/>
          {errors.firstName && <p className='err-mess'>{errors.firstName.message}</p>}
      </div>
      <br />

      <div>
        <lable>Middle Name</lable>
        <input  {...register("MiddleName",{ required: true, maxLength: 20,
          pattern:{value:  /^[A-Za-z]+$/i,message:"last name is not as pre the rules"
          } })} />
          {errors.lastName && <p className='err-mess'>{errors.lastName.message}</p>}
          
      </div>
      <br />
      <div>
        <lable>last  Name</lable>
        <input  {...register("lastName" ,{ required: true, maxLength: 20,minLength:3,
          pattern:{value:  /^[A-Za-z]+$/i,message:"last name is not as pre the rules"
          }
         })} />
         {errors.lastName && <p className='err-mess'>{errors.lastName.message}</p>}
      </div>
      <br />
      <input type='submit' disabled={isSubmitting} />
    </form>
  )
}

export default App
