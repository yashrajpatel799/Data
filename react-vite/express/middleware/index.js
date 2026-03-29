const express=require('express')
const app =express()
const port =3001;
// buit in middle ware
app.use(express.json())
// // this is user defines middle middleware
// const logging  =function(req,res,next){
//     console.log("logging")
//     next();
// } 

// app.use(logging)
// const auth =function (req,res,next){
//     console.log("authiscate");
//     next()
// }
// app.use(auth)
// const vaidate =function (req,res,next){
//     console.log("Vidate ");
//     res.send("move out")
//     // next()
// }
// app.use(vaidate)

const route =require('./routes/Routes')
app.use('/api',route)

app.get('/',(req,res) =>{
    console.log("h")
    console.log(req.body)
    res.send('hello')
})

app.listen(port,()=>{
    console.log(`Jai shree Ganesha Namah post ${port}`)
})