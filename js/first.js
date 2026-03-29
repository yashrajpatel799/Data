console.log("hello");
console.log("shree");
console.log("ram");
age=12;
console.log(age);
name="yash";
console.log(name);
n=909.98;
console.log(n);
x=null;
console.log(x);
a=undefined;
console.log(a);
a=false;
console.log(a);
age="ram ram";
console.log(age);
Age="Ram  ram"
console.log(Age);
p=BigInt(123);
console.log(p);
A=Symbol("hello!");
console.log(A);
//  in naming a variable by using _ $ and alphbet and digit .
// it is case sensetive.
//  var : redeclared and update
//  let : no redclared but update
//  const  : no update and no redeclared
var e=10;
console.log(e);
var e=65;
console.log(e);

let s=23;
console.log(s)
s=54;
console.log(s)

const t=67;
console.log(t);
console.log(typeof(name));
console.log(typeof(x));
console.log(typeof(age));
console.log(typeof(a));
console.log(typeof(n));
console.log(typeof(p));
console.log(typeof(A));
// console.log(typeof(t));


const Student = {
    Name : "yash",
    age1 : 23,
    cgpa :9.9,
    classNo :110,
    ispass : true


};

console.log(Student);
console.log(typeof(Student));
console.log(Student.Name);
console.log(Student["Name"]);
console.log(Student.age1);
Student["age1"] =Student["age1"] +1;
console.log(Student.age1);


const pen ={
    name: "parker jotter stand CT ball pen",
    mrp: 285,
    discount :5,
};

console.log(pen);
pen["price"] = pen["mrp"] - (pen["mrp"] * pen["discount"] * 0.01);
console.log(pen["price"])