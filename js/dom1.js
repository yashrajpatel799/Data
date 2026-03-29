// crete and add
// 1 crete
let newb = document.createElement("button");
newb.innerText = "click me";
console.log(newb)
//  2 add
let div= document.querySelector("div")
div.before(newb)
//  append :- add at last of node
// prepend :- add start of node
//  before : before the node get start
// after ; after the node