const express=require('express')
const app =express()
const port =3000;
app.get('/',(res,req) =>{
    res.send('hello')
})

app.listen(port,()=>{
    console.log("Jai shree Ganesha Namah")
})