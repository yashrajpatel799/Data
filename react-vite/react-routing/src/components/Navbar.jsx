import React from 'react';
import { Link } from 'react-router-dom';

const Navbar = () => {
  return (
    <Navbar style={{ padding: '10px', background: '#f0f0f0' }}>
      <Link to="/" style={{ marginRight: '10px' }}>Home</Link>
      <Link to="/about" style={{ marginRight: '10px' }}>About</Link>
      <Link to="/dashboard">Dashboard</Link>
    </Navbar>
  );
};

export default Navbar;