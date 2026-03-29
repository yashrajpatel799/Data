//  to create string search mnd to more fuction and method 
// string is immutable while array is mutable
let n="yash\npatel";
let a=' Yash\tpatel ';
console.log(n)
console.log(a);
// function
console.log(a.length);
console.log(n.length);

//  string method : these is block of code (built in function) which make change in the string

console.log(n.toUpperCase())
console.log(n.toLowerCase())
console.log(a.trim()) 
console.log(a.slice(3,7))
console.log(n.concat(a))
console.log(a.replace("s","k"))
console.log(a.charAt(4))



//  string slicing
console.log(n[0],n[3],n[-1],n[4]);

// template Literal :- it is special type of list
//  string Interpolation :- it type templetre Literal which use `${}` inside the string
let s=`this is template Literal`;
console.log(s)
console.log(typeof(s))


let obj ={
    item:"pen",
    price:10,
};
console.log("the cost of",obj.item,"cost is", obj.price,"rupees" )
let specicalstring =`the cost of ${obj.item} cost is ${obj.price} rupess`
console.log(specicalstring)


//  question

let user = prompt("enter your name")
let first = "@"
let size = user.length
let username = `${first}${user}${size}`
console.log(username)
