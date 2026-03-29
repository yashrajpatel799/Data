import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/HOme';
import Paste from './pages/Paste';
import ViewPaste from './pages/ViewPaste';

function App() {
  return (
    <Router>
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/paste" element={<Paste />} />
        <Route path="/viewpaste" element={<ViewPaste />} />
      </Routes>
    </Router>
  );
}

export default App;