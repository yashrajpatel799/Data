import React, { useEffect, useState } from 'react';

const Time = () => {
  const [sec, setSec] = useState(0);

  useEffect(() => {
    const interval = setInterval(() => {
      setSec(prev => prev + 1);
    }, 1000);

    return () => {
      clearInterval(interval);
    };
  }, []);

  return (
    <div>
      <h1>Seconds: {sec}</h1>
    </div>
  );
};

export default Time;