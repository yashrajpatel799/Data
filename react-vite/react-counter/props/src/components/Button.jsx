// import React from 'react'

// const Button = (props) => {
//   return (
//     <div>
//           {props.children}
//           <button onClick={props.handlerClick} ></button>
//               {props.text}
//     </div>
    
//   )
// }

// export default Button
import React from 'react';

const Button = (props) => {
  return (
    <div>
      {props.children}
      <button onClick={props.handlerClick}>
        {props.text}
      </button>
    </div>
  );
};

export default Button;