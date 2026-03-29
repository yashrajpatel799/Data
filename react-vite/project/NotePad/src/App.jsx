import Navbar from './components/Navbar'
import ViewePaste from './components/ViewePaste'
import Home from './components/Home'
import Paste from './components/Paste'
import { createBrowserRouter, RouterProvider } from 'react-router-dom'
import './App.css'

const router = createBrowserRouter([
  {
    path: "/",
    element: (
      <div>
        <Navbar />
        <Home />
      </div>
    )
  },
  {
    path: "/paste",
    element: (
      <div>
        <Navbar />
        <Paste />
      </div>
    )
  },
  {
    path: "/paste/:id",
    element: (
      <div>
        <Navbar />
        <ViewePaste />
      </div>
    )
  }
])

function App() {
  return (
    <div>
      Jai Shree Ganesh Namah
      <RouterProvider router={router} />
    </div>
  )
}

export default App