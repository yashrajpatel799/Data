console.log("ram")
a=5;
b=2;
c="5";
console.log("a>b",a>b)
console.log("a<b",a<b)
console.log("a!=b",a!=b)
console.log("a==b",a==b)
console.log("a==c",a == c)
console.log("a===c",a===c)  
console.log("a+b",a+b)
console.log("a-b",a-b)
console.log("a/b",a/b)
console.log("a*b",a*b)
console.log("a%b",a%b)
console.log("a^b",a**b)
console.log("a+b",a+b)
console.log("a++ ,a : ",a++,",",a)


let age=5;
if(age>=18){
    console.log("you can give the vote");
}else if(age<=20){
    console.log("not")
}

//  ternary operator  condition ? if ture  result: false result;
age>=18? console.log("adult") : console.log("Teen")

let day = 1;
switch (day) {
    case 1 :
        console.log("monday");
        break;
        
    case 2 :
        console.log("Tuesday");
        break;

    case 3 :
        console.log("wendsady");
        break;

    default:
    console.log(" wrong choice");          
}
//  for , do while, while just same c++

// for-of
str="YashRajPatel"
let length =0;
for(let val of str){
    console.log("val : ", val);
    length++;
}
console.log(length)


//  for-in it for object and array

let student = {
    name : "yash",
    age : 21,
    cgpa : 9.3,
    istrue : true,
};

for(let key in student){
    console.log("key : " ,key ,",value : ",student[key])
}

for(let i=0;i<=100;i=i+2){
    console.log(i)
}
// let n =25;
// let user =prompt("guess the no.")
// while(n != user){
//     console.log("wrong guess  guess again")
//     let =prompt("guess the no.")
// }

