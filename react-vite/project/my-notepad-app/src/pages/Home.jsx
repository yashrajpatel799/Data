import { useDispatch } from 'react-redux';
import { addNote } from '../features/pasteSlice';
import { useState } from 'react';

export default function Home() {
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const dispatch = useDispatch();

  const handleAdd = () => {
    dispatch(addNote({ id: Date.now(), title, content }));
    setTitle('');
    setContent('');
  };

  return (
    <div className="p-6">
      <input
        type="text"
        placeholder="Enter Title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        className="border p-2 w-full mb-4"
      />
      <textarea
        placeholder="Enter Text"
        value={content}
        onChange={(e) => setContent(e.target.value)}
        className="border p-2 w-full mb-4"
      />
      <button
        onClick={handleAdd}
        className="bg-blue-500 text-white px-4 py-2 rounded"
      >
        Create Note
      </button>
    </div>
  );
}