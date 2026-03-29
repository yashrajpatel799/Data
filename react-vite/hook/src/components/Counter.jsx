// import React from 'react'
// import './counter.css'

// const counter = () => {
  //const [count,setCount] =useSTste(0)
//   return (
//     <div className="counter-container">
//         <p id='para'>You have clicked 0  times</p>
//         <button id='btn' onclick={() => {setcount(count+1)}> Click Me</button>
      
//     </div>
//   )
// }

// export default counter
// src/components/Counter.jsx
import  React,{ useState } from "react";
import "./Counter.css";

function Counter() {
  const [count, setCount] = useState(0);

  return (
    <div className="counter-container">
      <h2>You clicked {count} times</h2>
      <button id='btn' onClick={() => setCount(count + 1)}>Click me</button>
    </div>
  );
}

export default Counter;