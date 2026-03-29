const {
  Schema,
model} = require("mongoose");

const UserSchema = new Schema({
  name: {
    type: String,
    required: true,
    maxlength: 50
  },
  age:{
    type:Number,
    required:true
  },
  wieght:{
    type:Number
  },
  createdAt: {
    type: Date,
    default: Date.now,
  },
});

const Userodel = model("User", UserSchema)

module.exports = UserModel