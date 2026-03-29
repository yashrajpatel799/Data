const express = require('express');
const router = express.Router();
const User = require('../models/User'); // Import the Model created above

// POST Request to create a new user
router.post('/users', async (req, res) => {
    try {
        const { name, email, age } = req.body;

        // Create a new instance of the User model
        const newUser = new User({
            name,
            email,
            age
        });

        // Save to MongoDB
        const savedUser = await newUser.save();
        
        res.status(201).json({
            message: "User created successfully!",
            data: savedUser
        });
    } catch (error) {
        res.status(400).json({ error: error.message });
    }
});

module.exports = router;


// 2. READ: See all people in the hostel
// router.get('/students', async (req, res) => {
//     try {
//         const students = await Hostle.find();
//         res.json(students);
//     } catch (error) {
//         res.status(500).json({ error: error.message });
//     }
// });

// 3. DELETE: Remove only one person by their Database ID
// router.delete('/delete-student/:id', async (req, res) => {
//     try {
//         const deletedStudent = await Hostle.findByIdAndDelete(req.params.id);
//         if (!deletedStudent) {
//             return res.status(404).json({ message: "Student not found" });
//         }
//         res.json({ message: "One student record deleted successfully" });
//     } catch (error) {
//         res.status(400).json({ error: error.message });
//     }
// });

