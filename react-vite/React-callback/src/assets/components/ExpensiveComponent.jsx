import React, { useState, useMemo } from 'react';

const ExpensiveComponent = () => {
  const [count, setCount] = useState(0);
  const [text, setText] = useState("");

  const expensiveCalculation = useMemo(() => {
    console.log("Running expensive calculation...");
    let result = 0;
    for (let i = 0; i < 1000000000; i++) {
      result += i;
    }
    return result;
  }, []); // empty dependency → runs only once

  return (
    <div>
      <input
        type="text"
        value={text}
        onChange={(e) => setText(e.target.value)} 
        placeholder="Type something"
       />
      <p>Expensive calculation: {expensiveCalculation}</p>
      <button onClick={() => setCount(prev => prev + 1)}>
        Increment count ({count})
      </button>
    </div>
  );
};

export default ExpensiveComponent;
