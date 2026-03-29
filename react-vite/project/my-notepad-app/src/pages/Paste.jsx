import { useSelector } from 'react-redux';
import { useState } from 'react';

export default function Paste() {
  const notes = useSelector((state) => state.paste.notes);
  const [search, setSearch] = useState('');

  const filteredNotes = notes.filter(
    (note) =>
      note.title.toLowerCase().includes(search.toLowerCase()) ||
      note.content.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="p-6">
      <input
        type="text"
        placeholder="Search Notes"
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="border p-2 w-full mb-4"
      />
      <ul>
        {filteredNotes.map((note) => (
          <li key={note.id} className="border p-2 mb-2">
            <strong>{note.title}</strong>
            <p>{note.content}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}