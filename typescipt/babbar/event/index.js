function changetext(event){
    console.log(event)
    let fpara = document.querySelector('#fpara')
    fpara.textContent='jai shree ram'
}

// let f = document.querySelector("#fpara")
// f.addEventListener('click',changetext)
// // f.removeEventListener('click', changetext)


// let a = document.querySelector('#a')
// a.addEventListener('click',function(){
//     let anchor = document.querySelector('#a')
//     event.preventDefault()
//     anchor.textContent='click done'
// });


// let paras = document.querySelectorAll('p')

// function alertp (event){
//     alert(" you have clicked  " + event.target.textContent)
// }

// for(let i = 0; i<paras.length; i++) {
//     let p = paras[i];
//     console.log("eventlister is addded")
//     p.addEventListener('click',alertp)
// } 


let mydiv = document.querySelector('#wapper')

mydiv.addEventListener("click",alertd)


function alertd(event){
    if(event.target.nodeName === "SPAN"){
        alert("youe clicked" + event.target.textcontent)
    }
}