import { useSelector, useDispatch } from 'react-redux';
import { updateNote } from '../features/pasteSlice';
import { useState } from 'react';

export default function ViewPaste() {
  const notes = useSelector((state) => state.paste.notes);
  const dispatch = useDispatch();
  const [selectedId, setSelectedId] = useState(null);
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');

  const handleUpdate = () => {
    dispatch(updateNote({ id: selectedId, title, content }));
    setSelectedId(null);
    setTitle('');
    setContent('');
  };

  return (
    <div className="p-6">
      <select
        onChange={(e) => {
          const note = notes.find((n) => n.id === Number(e.target.value));
          setSelectedId(note.id);
          setTitle(note.title);
          setContent(note.content);
        }}
        className="border p-2 w-full mb-4"
      >
        <option>Select a note</option>
        {notes.map((note) => (
          <option key={note.id} value={note.id}>
            {note.title}
          </option>
        ))}
      </select>

      {selectedId && (
        <>
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="border p-2 w-full mb-4"
          />
          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            className="border p-2 w-full mb-4"
          />
          <button
            onClick={handleUpdate}
            className="bg-green-500 text-white px-4 py-2 rounded"
          >
            Update Note
          </button>
        </>
      )}
    </div>
  );
}