// try{
//     console.log("try block")
//     console(x)
//     console.log(" try block ends here")
// }
// catch(error){
//     console.log("hello")
//     console.log("I am inside catch block ")
//     console.log("your error is here",error)
// }
// finally{
//     console.log(" I will run everytime , as i am finally block")
// }

try {
    console.log(x);
}
catch(e){
    throw new Error(" Invalid Json")
}
finally{
    console.log("hello")
}