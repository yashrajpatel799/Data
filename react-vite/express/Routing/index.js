const express = require('express')
const app = express()
const port = 3000
const item =require('./router/item')
app.use('/api',item)


app.listen(port, () => {
  console.log(`Example app listening on port ${port}`)
});