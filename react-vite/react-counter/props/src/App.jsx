// import React from 'react';
// import Card from './components/Card';  // Capitalized to match the component
// import Button from './components/Button';

// const App = (props) => {
//   const [count,setCount] = useState(0);
//   function handlerClick() {
//     setCount(count+1)
//   }
//   function App(){
//     setCount(count +1)
//   }
//   return (
//     <div>
//       <Button 
//       incrementCount={handlerClick}
//       text="Click Me">
//         <h1>{count}</h1>
//       </Button>
      
//       <Card name="shiv">
//         <p> Jai shree Ram</p>
//         <h5> Trying to be conistest in this</h5>
//       </Card>
//       <Card>

//         <h2>hii</h2>
//       </Card>
//       <Card children=" this can active child is present">

//       </Card>
//     </div>
    
//   );
// };

// export default App;
import React, { useState } from 'react';
import Card from './components/Card';
import Button from './components/Button';

const App = (props) => {
  const [count, setCount] = useState(0);

  function handlerClick() {
    setCount(count + 1);
  }

  return (
    <div>
      <Button handlerClick={handlerClick} text="Click Me">
        <h1>{count}</h1>
      </Button>
{/* 
      <Card name="shiv">
        <p>Jai Shree Ram</p>
        <h5>Trying to be consistent in this</h5>
      </Card>

      <Card>
        <h2>Hi</h2>
      </Card>

      <Card>
        This can activate child if present
      </Card> */}
    </div>
  );
};

export default App;