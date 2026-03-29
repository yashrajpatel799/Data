import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import Card from "./components/Card"
import logout from "./components/logout"
import login  from "./components/login"
function App() {
  const [name,setname]=useState("")
  const [isloggin,setlogging] =useState(false)
  if(isloggin){
    return (
      <button>logout</button>
      // <logout/>
    )
  } else{
    return (
      <button>login</button>
    )
  }


  // return (
    
  //   <div>
  //       <Card title="task 1" name={name} setname={setname}/>
  //       <p> this is an under parents :{name}</p>
  //       <Card title="task 2" name={name} setname={setname}/>
  //       <p> this is an under parents :{name}</p>

  //   </div>
      
  // )
}

export default App
