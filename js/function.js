//  fuction :- it is an block cxode that perform specific task , it can use  whenever neede
function functionName(msg){ //parameter
    console.log('hello')
}

functionName("i love india");//argument
functionName(" india");

function sum(x,y){
    //console.log(x+y);
    return x+y;
}

val=sum(2,3)
console.log(val)

function cvowel(msg){
    count=0;
    for(val of msg){
        if( val === "a" || val==="i" || val ==="e" || val=== "o" || val ==="u"){
            count++;
        }
    }
    return count;
}


let a = cvowel("abc")
console.log(a)

let ar = [1,2,3,4,5]
ar.forEach(function printVal(val){
    console.log(val)
}) 

let city =["delhi","mumbai","kolkata"];
city.forEach(function cityname(val,ind,city){
    console.log(val.toUpperCase(),ind,city)
})


let nums=[54,56,98,57,97]
nums.map((val)=> {
    console.log(val);
})

 let newarr=nums.map((i) => {
    // console.log(i*i)
    return i*i
})
console.log(newarr);

let even = nums.filter((i) =>{
    return i%2 === 0; 
})
console.log(even);
let odd = nums.filter((i) =>{
    return i ; 
})
console.log(even);

let num =[5,8,6,9,101,1,3]
 const outp = num.reduce((prev, curr) =>{
    return prev > curr ? prev : curr;
 })

console.log(outp);



let user = prompt("enter the no.")
arra =[]
for(let i = 1; i<=user;i++){
    arra[i-1] = i
}
console.log(arra)
let sum1 =arra.reduce((res,cur) =>{
    return res+ cur;
})
console.log(sum1)
