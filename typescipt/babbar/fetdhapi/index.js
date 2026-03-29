// const { response } = require("express");

// async function getata() {
//     //get request async ,await make  it done then move
//     let response = await fetch('https://jsonplaceholder.typicode.com/posts')
//     //parse- json async
//     let data = await response.json();
//     console.log(data)
// }
// getata()



const url = "https://jsonplaceholder.typicode.com/posts";
const myHeaders = {
  "Content-Type": "application/json"
};
const option = {
  method: "POST",
  body: JSON.stringify({ username: "Love you india" }),
  headers: myHeaders,
};

async function getdata() {
  try {
    const response = await fetch(url);
    const data = await response.json();
    console.log("Fetched data:", data);
  } catch (error) {
    console.error("Error fetching data:", error);
  }
}

async function postdata() {
  try {
    const response = await fetch(url, option);
    const data = await response.json();
    console.log("Post data response:", data);
  } catch (error) {
    console.error("Error posting data:", error);
  }
}

async function processdata() {
    await postdata();
    await getdata();
    
}
processdata();
