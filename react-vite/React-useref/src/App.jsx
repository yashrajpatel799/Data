import { useEffect, useState,useRef } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'

function App() {






  // const [count, setCount] = useState(0)
  // let val =useRef(0)
  // let btnref=useRef()
  // function handleIncresement(){
  //     setCount(count +1)
  //     val.current = val.current +1;
  //     console.log("meai render ho gya",val.current)
  // }
  // function colorchange(){
  //   btnref.current.style.background='red'
  //   btnref.current.style.background='green'
     
  // }
  // useEffect(() =>{
  //   console.log("maei render ho gya")

  //   // first

  //   // return () =>{
  //   //   second
  //   // }
  // })
  const [time,settime]=useState(0);
  let timeref= useRef(null);

  function starttimer(){
    timeref.current = setInterval(()=>{
      settime(time => time + 1);
    },1000);
  }
  function stoptimer(){
    clearInterval(timeref.current);
    timeref.current=null;
  }
  function resettimer(){
    stoptimer();
    settime(0);
    
  }


  return (
   <div>
    <h1> Stop Watch:{time} second</h1>
    <button onClick={starttimer}>
      Start
    </button>
       <br/> <br/>
        <button onClick={stoptimer}>
      Stop
    </button>
       <br/> <br/>
    <button onClick={resettimer}>
      Reset
    </button>
       <br/> <br/>



{/* 
       jai Shree Ganeshayam Namah
      <br/>
      <button onClick={handleIncresement} ref={btnref}>
        Incresement
      </button>

      <br/>
      <button onClick={colorchange} >
        Color change 
      </button>

      <div>
        Count :{count}
      </div>  */}

   </div>
  )
}

export default App
