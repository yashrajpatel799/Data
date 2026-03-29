import { createSlice } from '@reduxjs/toolkit';

const pasteSlice = createSlice({
  name: 'paste',
  initialState: {
    notes: []
  },
  reducers: {
    addNote: (state, action) => {
      state.notes.push(action.payload);
    },
    updateNote: (state, action) => {
      const { id, title, content } = action.payload;
      const noteIndex = state.notes.findIndex(note => note.id === id);
      if (noteIndex !== -1) {
        state.notes[noteIndex] = { id, title, content };
      }
    }
  }
});

export const { addNote, updateNote } = pasteSlice.actions;
export default pasteSlice.reducer;