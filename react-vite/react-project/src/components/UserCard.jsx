import React from 'react'
import "./UserCard.css"




const UserCard = (props) => {
  return (
    <div className='user-container'>
      <p id='user-name'>{props.name}</p>
      <img id='user-img' src={props.img} alt={props.name}></img>
      <p id='user-dec'>{props.description}</p>
    </div>
  )
}

export default UserCard
  