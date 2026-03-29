
// const dotenv =require('dotenv');
// dotenv.config();
// const mongoose = require('mongoose');

// const connectDB = async () => {
//   try {
//     const conn = await mongoose.connect(process.env.MONGOOSE_URI, {
//       useNewUrlParser: true,
//     });
//     console.log(`MongoDB Connected: {conn.connection.host}`);
//   } catch (error) {
//     console.error(error.message);
//     process.exit(1);
//   }
// }
// module.exports=connectDB
const dotenv = require('dotenv');
dotenv.config();
const mongoose = require('mongoose');

const connectDB = async () => {
  try {
    const conn = await mongoose.connect(process.env.MONGOOSE_URI); 
    // Fixed: added $ for template literal
    console.log(`MongoDB Connected: ${conn.connection.host}`); 
  } catch (error) {
    console.error(error.message);
    process.exit(1);
  }
}
module.exports = connectDB;