require('dotenv').config();
const express = require('express');
const connectDB = require('./db');
const appRoutes = require('./routes/app'); // Import the routes

const app = express();
app.use(express.json());

connectDB();

// Use the routes with a prefix
app.use('/api', require('./routes/app')); 

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));