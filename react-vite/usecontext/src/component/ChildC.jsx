import React, { useContext } from 'react';
import { Usertheme } from '../App';  // ✅ Make sure this matches the actual context name

const ChildC = () => {
    const [theme,settheme] = useContext(Usertheme);  // ✅ Use the correct context
    function handleclick(){
        if(theme==='light'){
           settheme('dark')
        } else{
            settheme('light')
        }
    }

  return (
    <div>
      <p>Hello</p>
      <button onClick={handleclick} >
          changetheme
      </button>
    </div>
  );
};

export default ChildC;