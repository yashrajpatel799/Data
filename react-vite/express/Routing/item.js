const express = required('express')
const router =express.Router()






router.get('/', (req, res) => {
  res.sendFile('./dummy.HTML')
})
router.post('/items',(req,res) => {
   res.json({"x":1,"y":2,"z":3})
})
router.put('/items/:id',(req,res) => {
    res.send(" Got put request")
})
router.delete('/items/:id',(req,res) => {
    res.send(" Got delete request")
})

module.exports = router
 