let a=[]
let b =[12,2,34,2,5,324]
let c=["ram", 21 , "shyam"]


for(let i=0; i<=c.length;i++){
    console.log(c[i])
}
for(let i of c){
    console.log(i)
}
for(let i in c){
    console.log(c[i])
}

let marks=[58,89,55,80,65,45,78,78,45,12,69,56]
let sum = 0;
for( i of marks){
    sum = sum + i;
    let offer = i/10
    i= i-offer;
    console.log(i)

}
console.log(sum)

// method
marks.push(90);
console.log(marks)

marks.pop
console.log(marks)
console.log(typeof(marks))

let str = marks.toString()
console.log(marks)
console.log(typeof(marks))
console.log(typeof(str))

ar1=["spiderman", "thor","ironman" ,"Doctor strange","black Widow", "antman","hulk"]
ar2=["Capitan America","deadpool" ,"Black Panter","Capitian Marvel",""]
ar3=ar1.concat(ar2);
console.log(ar1,ar3)
ar1.unshift("ram")
ar1.unshift("ram1")
console.log(ar1)
ar1.shift()
console.log(ar1)
 console.log(ar1.slice(4,6))  
// .splice(sarting index, no. of element delete,no.of element add)
console.log(ar1.splice(4,1,"ram1","shyam","radha"))
console.log(ar1)

let company=[ "bloomberg","microsoft","uber","google,ibm","Netflix"]
console.log(company.shift())
console.log(company.splice(1,1,"ola"))
company.push("Amaxon")
console.log(company)