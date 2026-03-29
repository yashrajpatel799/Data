// open the mongodb atlas project two clucter and connect 
// open Postman  get/post  http://localhost:3000/api/products
//put/delete http://localhost:3000/api/products/<product Id>


const express = require('express');
const connectDB = require('./config/db');
const dotenv = require('dotenv');
const productRoutes = require('./routes/productRoutes');

const app = express();
dotenv.config();
const port = process.env.PORT || 5000;

connectDB();
app.use(express.json());

app.get('/', (req, res) => {
  res.send('Hello World!');
});

app.use('/api', productRoutes);

app.listen(port, () => {
  console.log(`Product app listening on port ${port}`);
});