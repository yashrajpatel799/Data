// console.log("hello");
// window.console.log("Ram Ram");
// alert("hare krishna");
// console.dir(document.body);
// console.log(document.body);
// console.dir(document.body.childNodes[1]);
// let heading= document.getElementById("heading");
// console.dir(heading);
// let headings= document.getElementsByClassName("heading");
// console.dir(headings);
// console.log(headings);

// let tagn = document.getElementsByTagName("p");
// console.dir(tagn)
// let ele = document.querySelector("p")
// console.dir(ele);
let divs = document.querySelectorAll("heading");

let ind = 0;

for (let dv of divs) {
    dv.innerText = `new unique value ${ind}`;
    ind++;
}

