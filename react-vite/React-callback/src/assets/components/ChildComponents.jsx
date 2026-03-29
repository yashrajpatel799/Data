import React from 'react'

const childComponents = React.memo(
    (props) => {
       console.log("it get re-Rander")
       return (
   
          <div>
            <button onClick={props.handleClick}>
               {props.buttonName}
           </button>
         </div>
        )
   }
);   

export default childComponents
