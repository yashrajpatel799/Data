// const express=require('express');
// const app = express();
// const connectDB =require('./db');

// const PORT = 3000;

// app.use(express.json());
// connectDB();
// app.get('/',(req,res) =>{
//     console.log("I am inside home page");
//     res.send("hello")
// })

// app.listen(PORT ,()=>{
//     console.log("  Jai Shree ram")
// })
const express = require('express');
const app = express();
const connectDB = require('./db');

const PORT = 3000;

app.use(express.json());

// Initialize connection
connectDB();

app.get('/', (req, res) => {
    console.log("I am inside home page");
    res.send("hello");
});

app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});