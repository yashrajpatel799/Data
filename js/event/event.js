let btn1 =document.querySelector("#btn1");

btn1.onclick=(e) => {
    console.log(" btnl was clicked")
    let a = 25;
    a++;        
    console.log(a);
    console.log(e.type);
    console.log(e.target);
    console.log(e.clientX,e.clientY);

};
let div= document.querySelector("div");
div.onmouseover=() => {
    console.log("you arer on div")
};
let btn2=document.querySelector("#btn2")
btn2.addEventListener("click", (e)=>{
    console.log("button was clicked");
    console.log(e)
    console.log(e.type)
});
btn2.addEventListener("click",()=>{
    console.log("button2  was click - handler1 ")
})
 const handle2=()=>{
    console.log("button2  was click - handler2")
}
btn2.addEventListener("click",()=>{
    console.log("button2  was click - handler3 ")
})
btn2.addEventListener("click",()=>{
    console.log("button2  was click - handler4 ")
})
btn2.removeEventListener("click",handle2)


// let cmode= "light";
// btn2.addEventListener("click", () => {
//     if(cmode ==="light"){
//         cmode="dark";
//         document.querySelector("body").style.backgroundColor="black";

//     }else{
//         cmode="light";
//         document.querySelector("body").style.backgroundColor="red";
//     }
//     console.log(cmode)
// })

let cmode= "light";
let body= document.querySelector("#mode")
btn2.addEventListener("click", () => {
    if(cmode ==="light"){
        cmode="dark";
        document.querySelector("body").classList.add("dark");
        body.classList.add("dark");
    }else{
        cmode="light";
        document.querySelector("body").classList.add("light");
        body.classList.add("light");
    }
    console.log(cmode)
})