const express =require('express')
const route=express.Router()
// middle ware
const auth =function (req,res,next) {
    console.log(" Iam inside auth middleware")
    req.user={userId:1,role:"student"}
    if(req.user){
        next()
    } else{
        res.json({
            success:false,
            message:"NOt a valid user"
        })
    }
}
const isstudent =function(req,res,next){
    console.log("student")
    if(req.user.role === "student") {
        next()
    } else{
        res.json({
            success:false,
            message:"Access Denied "
        })
    }
}
const isadmin =function(req,res,next) {
    console.log("admin")
    if(req.user.role ==='admin'){
        next();
    } else{
        res.json({
            success:false,
            message:"this forf admin"
        })
    }
}

//routers
route.get("/student",auth,isstudent,(req,res)=>{
    console.log(" i Am inside route")
    res.send("student page")
})
route.get("/admin",auth,isadmin,(req,res)=>{
    console.log(" i Am inside route")
    res.send("Admin page")
})
module.exports=route