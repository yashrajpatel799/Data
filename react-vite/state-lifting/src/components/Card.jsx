import React from 'react'

const Card = (props) => {
  return (
    <div>
        {props.title}
    <input type="text" onChange={(e) => props.setname(e.target.value)}/>
    <p> Name state variable ki value card : {props.name}</p>
    </div>
  )
}

export default Card