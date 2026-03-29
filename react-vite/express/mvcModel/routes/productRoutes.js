const express = require('express');
const router = express.Router();
const { getproduct, createproduct, updateproduct, deleteproduct } = require('../controller/productController');

router.get('/products', getproduct);
router.post('/products', createproduct);
router.put('/products/:id', updateproduct);
router.delete('/products/:id', deleteproduct);

module.exports = router;