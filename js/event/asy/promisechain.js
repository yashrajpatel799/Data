function getdata(dataid){
    return new Promise((resolve,reject)=>{
        setTimeout(() => {
            console.log("data",dataid)
            resolve("sucess")
        },2000)
    })
}




//async-Await async

async function grtdata() {
    console.log(" getting data1 ...")
    await getdata(1);
    console.log(" getting data2 ...")
    await getdata(2);
    console.log(" getting data3 ...")
    await getdata(3);
    
}
grtdata()
//IIFE 1 type 

( async function (){
    console.log(" getting data1 ...")
    await getdata(1);
    console.log(" getting data2 ...")
    await getdata(2);
    console.log(" getting data3 ...")
    await getdata(3);

});
//IIFE 2 type 
//IIFE 3  type 


// promise chain
// console.log(" getting data1 ...")
// getdata(1)
// .then((res)=>{
//     console.log(" getting data2 ...")
//     return getdata(2);
// })
// .then((res)=>{
//     console.log(" getting data3 ...")
//      return getdata(3);

// })
// .then((res)=>{
    
//      console.log(res);

// })


// callbackhell
// getdata(1,()=>{
//     console.log(" getting data1 ...")
//     getdata(2,()=>{
//         console.log(" getting data2 ...")
//         getdata(3,()=>{
//            console.log(" getting data3 ...")
    
//          })
    
//      })
// })

//async-Await async : return promise , awit : pause the exexczution on it surroundiniig

async function hello(){
    console.log("ram")
}
function api(){
    return new Promise((resolve,reject)=>{
        setTimeout(() => {
            console.log("data")
            resolve(200)
        },2000)
    })
}
async function getwheather() {
    await api()
    await api()
}







































































































































































































































