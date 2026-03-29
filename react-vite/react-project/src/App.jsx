import { useState } from 'react'

import './App.css'
import UserCard from './components/UserCard'

import sc2 from "../components/assets/screenshot_2026_02_08.png";
import sc1 from "../components/assets/screenshot_2025_12_04.png";
import god from "../components/assets/saraswati_448x448.png";


function App() {
 
  return (
    <div>
      <UserCard  name="god of Knowledge" description="please bless me" img={sc1}/>
      <UserCard  name="one of goddes" description="dec2" img={sc2}/>
      <UserCard name ="swan" description="dec3" img={god}/>
    </div>
  )
}
export default App