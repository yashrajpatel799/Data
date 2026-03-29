// import { createBrowserRouter, RouterProvider } from "react-router-dom";
// import About from './components/About';
// import Dashboard from './components/Dashboard';
// import Home from './components/Home';
// import './App.css';

// const router = createBrowserRouter([
//   {
//     path: '/', // Changed from './'
//     element: <Home />,
//   },
//   {
//     path: '/about',
//     element: <About />, // Fixed typo: elemrnt -> element
//   },
//   {
//     path: '/dashboard', // Changed from './Dashboard'
//     element: <Dashboard />,
//   },
// ]);

// function App() {
//   return (
//     <div>
//       <RouterProvider router={router} />
//     </div>
//   );
// }

// export default App;
import { createBrowserRouter, RouterProvider } from "react-router-dom";
import About from './components/About';
import Dashboard from './components/Dashboard';
import Home from './components/Home';
import Navbar from './components/Navbar';
import './App.css';

const router = createBrowserRouter([
  {
    path: '/',
    element: (
      <>
        <Navbar />
        <Home />
      </>
    ),
  },
  {
    path: '/about',
    element: (
      <>
        <Navbar />
        <About />
      </>
    ),
  },
  {
    path: '/dashboard',
    element: (
      <>
        <Navbar />
        <Dashboard />
      </>
    ),
  },
]);

function App() {
  return (
    <RouterProvider router={router} />
  );
}

export default App;