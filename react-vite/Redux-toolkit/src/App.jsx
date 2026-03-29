import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'
import { useDispatch, useSelector } from 'react-redux'
import { decrement, increment ,incrementByAmount,reset} from './features/counter/counterSlice'

function App() {
  const[amount,setAmount]=useState(0)
  const count =useSelector((state)=> state.counter.value);
  const dispatch =useDispatch(); 
function handleIncrementClick(){
   dispatch(increment())
}
function handleDecrementClick() {
   dispatch(decrement())
}
 function handleResetClick(){
   dispatch(reset());
}
function handleamount(){
  dispatch(incrementByAmount(amount ))
}
  return (
    <div className='container'>
      <h1>jai shree Ganeshay Naham</h1>
      <button onClick={handleIncrementClick}>+</button>
        <p>Count :{count}</p>

      <button onClick={handleDecrementClick}>-</button>
      <br />
      <button onClick={handleResetClick}>Reset</button>
      <br/>
      <input
         type='Number'
         value={amount}
         placeholder='Enter the Amount'
         onChange={(e) => setAmount(e.target.value)}
        />
      <br />
      <button onClick={handleamount}>set by an Amount</button>  
        
      
    </div>
  )
}
export default App
