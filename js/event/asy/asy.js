// const getpromise = () => {
//       return new Promise((resolve,reject) => {
//         console.log("i am a promise");
//         resolve("some errror")
// });
// }

// let promise1 = getpromise();

// promise1.then(()=> {
//     console.log(" promise fore")
// })
// promise1.catch(()=> {
//     console.log(" rejected")
// })

// function geet(data,ndata) {
//     return new Promise((resolve,reject) => {
//         setTimeout(() => {
//             // console.log(data,"data")
//             // resolve("sucess");
//             reject("h")
//             if(ndata){
//                 ndata();
//             }
//         },5000);
//     })
// }












//  function hl() {
//     console.log("h")
// }
// setTimeout(hl,2000)
//  console.log("one") 
//  console.log("two")
 
// setTimeout(() =>{ 
//     console.log("h")
// },5000);
//  console.log("three")
//   console.log("h")

//call hell

// function greet(data,gn){
//     setTimeout(()=>{
//         console.log("data",data)
//         if (gn){        
//     gn()}
//     },2000);
//   }
//   greet(1, () =>{
    
//     console.log("geting dsata2")
//     greet(2,()=>{
//         console.log("geting dsata3")
//         greet(3)
//     })
//   });


function asyfun1(){
    return new Promise ((resolve,reject) =>{
        setTimeout(() =>{
            console.log("some data1")
            resolve("sucess")
        },4000)
    })
}
function asyfun2(){
    return new Promise ((resolve,reject) =>{
        setTimeout(() =>{
            console.log("some data2")
            resolve("sucess")
        },4000)
    })
}
console.log("fetching..1")
let p1=asyfun1();
p1.then((res) =>{
    console.log(res);
    console.log("fetching....2")
    let p2=asyfun2();
    p2.then((res) =>{
    console.log(res);
});
});
p1.reject((re)=>{
    console.log("error")
})

