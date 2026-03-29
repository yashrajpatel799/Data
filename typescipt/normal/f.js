// // // console.log(a);
// // // const a=10;
// //  function car(){
// //     var a =10;
// //     let b= 56;
// //     const c=70;
// //  }
// //  function name(){
// //       console.log(b)
// //  }

// //  name()


// class name {
//     age = 23;
//     #wt=36;
//     greet(){
//         console.log(age);

//     }
//     walking(){
//        console.log(this.#wt);
//     }
//     get fetchwt(){
//         return this.#wt;
//     }
//     set updatewt(val){
//         this.#wt =val;
//     }

// }
// let yash = new name();
// // console.log(yash.walking())
// yash.walking()
// //  console.log(yash.fetchwt())
// let a = yash.fetchwt();
// console.log(a)

class student {
    age;
    #wt;
    constructor(age, weight) {
        this.age = age;
        this.#wt = weight;
    }
    greet() {
        console.log(this.age);
    }
    walking() {
        console.log(this.#wt);
    }
    get fetchwt() {
        return this.#wt;
    }
    set updatewt(val) {
        this.#wt = val;
    }
}

let ram = new student(17, 45);
ram.greet();       // ✅ prints 17
ram.walking();     // ✅ prints 45
console.log(ram.fetchwt); // ✅ prints 45
ram.updatewt = 50;
console.log(ram.fetchwt); // ✅ prints 50