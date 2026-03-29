// const employer = {
//     name :" hello",
//     cgpa:8.9,
//     printmarks : function (){
//         console.log("marks: ",this.marks);
//     },
// };


//  const fruit=["apple","mango"]

// to make protype  obj.__proto__(obj2)
const employ ={
   caltax1(){
    console.log("10%")
   },
   caltax2 :function (){
    console.log("10%")
   }
}
const karanArjun = {
    salary :80000,
} 

karanArjun.__proto__ = employ;


class toto {
    constructor(brand,milage){
        console.log(" creating")
        this.brand=brand
        this.milage=milage
    }
    start(){
        console.log("s")
    }
     stop(){
        console.log("p")
    }
}
let fortuner = new toto("fortuner",2.5)
let lexus = new toto("lexus",3)



// inheritence 
class parent {
    hello() {
         console.log("h")

    }
}
class child extends parent{
    h(){
         console.log("hi")
    }
}

let name = new child();
name.hello()
name.h()

//ex
let data ="se"
class user {
    constructor(name,email){
        this.name=name
        this.email=email
        
    }
    n(name){
        this.name=name
         console.log(name)
    }
    e(email){
        this.email=email
         console.log(email)
    }
    viewdata(){
        console.log("web")
        console.log("data",data)

    }


}
class admin extends user {
        editdata(){
            data="some new"

        }
    }
let yash =new user("yash","shy@gm")

yash.viewdata()

 let admin1=new admin("dean","dean@") 

 //try- catch
 a=5
 b=5
 console.log("a+b",a+b)
 console.log("a+b",a+b)
 console.log("a+b",a+b)
 try{
    console.log("a+b",a+c)
 } catch{
    console.log("c is not declared")
 }
 console.log("a+b",a+b)
 console.log("a+b",a+b)
 console.log("a+b",a+b)
 console.log("a+b",a+b)
