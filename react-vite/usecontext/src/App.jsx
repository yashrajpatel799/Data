import { createContext, useState } from 'react'
import './App.css'
import ChildA from './component/ChildA'

const Usertheme =createContext();

function App() {
  const [theme, settheme] = useState("light")

  return (
    <>
    <Usertheme.Provider value={{theme,settheme}}>
      <div id='continer' style={{background:theme==="light" ?"beight":"black"}}>
        <ChildA/>
      </div>  
        
    </Usertheme.Provider>    
    </>
  )
}

export default App
export  {Usertheme}
