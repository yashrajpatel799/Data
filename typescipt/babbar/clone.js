// let a ={
//     name :"ayan",
//     age : 23,
//     ht:5.3
// }

// let b={...a}

// a.age=10
// console.log(a)
// console.log(b)

// let e ={
//     val:10,
//     key:9
// }
// let c= Object.assign({},a,e)
// a.ht=3.9
// console.log(c)
// console.log(a)



let a = {
    name: "ayan",
    age: 23,
    ht: 5.3
};

let dest = {};
for (let key in a) {
    let newkey = key;
    let newvalue = a[key];  // use 'a' instead of 'src'
    dest[newkey] = newvalue;
}

console.log(dest);
