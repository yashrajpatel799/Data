import { useState ,useCallback} from 'react'

import ChildComponents from './assets/components/ChildComponents.jsx'
import './App.css'
import ExpensiveComponent from './assets/components/ExpensiveComponent.jsx'

function App() {
  <div>
    <ExpensiveComponent />
  </div>
  // const [count, setCount] = useState(0)
  // let handleClick =useCallback(() => {
  //    setCount(count + 1)
  // },[count]);

  // return (
  //   <div>
  //     Jai Shree Ganeshaya Namah
  //     <div>
  //       {count}
  //     </div>

  //       <div>
  //    <button onClick={handleClick}>
  //    Incresement
  //    </button>
  // </div>

  // <br/>

  // <div>
  //   <ChildComponents buttonName="click me1" 
  //        handleClick={handleClick}/>
  // </div>
  //</div>
  //  )
}

export default App
