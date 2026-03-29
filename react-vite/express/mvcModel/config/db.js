const mongoose = require('mongoose');
const dotenv =require('dotenv')
dotenv.config();


const connectDB = async () => {
  try {
    await mongoose.connect(process.env.MURI); // ✅ clean and modern
    console.log("MongoDB Connected...");
  } catch (err) {
    console.error("MongoDB connection failed:", err.message);
    process.exit(1);
  }
};

module.exports = connectDB;