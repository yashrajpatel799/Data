import { useState ,useMemo} from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'

function App() {
  const [count, setCount] = useState(0)
  const[input,setInput]=useState(0)

  function expansivetask(num){
    for( let i=0;i<1000;i++){}
    return num*2
  }


  let doublevalue=useMemo(() =>expansivetask(input),[input])


  return (


   <div>
    jai shree Ganeshaya nmah
      <button onClick={()=>setCount(count+1)}>
          Increment
      </button>
      <div>
       Count:{count}
      </div>
<br/><br/>
<input type='text'
placeholder='Enter the no.'
value={input}
onChange={(e) => setInput(e.target.value)} />
 <div>
   Double:{doublevalue}
 </div>



   </div>
  )
}

export default App
