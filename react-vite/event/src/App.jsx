import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import Time from "./components/Time"
import Fetch from './components/fetch'

function App() {
  const [count, setCount] = useState(0)
  function handleclick(){
    alert("I am Clicked")
  }
  function onhover(){
    setCount(count +1)
    // alert("you get hover")
  }
  function change(e){
    console.log("this is conents pasted here",e.target.value)
  }
  function sumit(e){
    e.preventDefault();
    alert("form is sumited ");

  }
  return (
    <div>
      <Time/>
      <Fetch/>



      {/* <button onClick={()=>alert("this is Immidate invoke if we don don,t use () => this")}>click me</button> */}


    {/* <form onSubmit={sumit}>
      <input type="text" onChange={change}/>
      <button type='sumit'>sumit</button>
    </form>
    </div> */}


    {/*  <div>
      <p onMouseOver={onhover} style={{border:"1px solid orange", color:"red"} }>
         THis is my Paragrap 

       </p>
       <button onClick={handleclick} >click me</button>
       <p>{count}</p> */}
     </div>
  )
}

export default App
