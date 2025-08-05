'use client'

import { useState } from 'react';
import axios from 'axios';

export default function Home() {
  const [text, setText] = useState('');
  const [audioUrl, setAudioUrl] = useState('');

  const handleInputChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    setText(event.target.value);
  };

  const handleButtonClick = async () => {
    if (text) {
      try {
        const response = await axios.get(`http://127.0.0.1:8000/tts/generate`, {
          params: { text },
          responseType: 'blob',
        });

        const url = URL.createObjectURL(new Blob([response.data], { type: 'audio/mpeg' }));
        setAudioUrl(url);
      } catch (error) {
        console.error('Error fetching audio:', error);
      }
    }
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white flex flex-col items-center justify-center p-4">
      <h1 className="text-4xl font-bold mb-6">Text to Speech</h1>
      <input
        type="text"
        value={text}
        onChange={handleInputChange}
        placeholder="Type something..."
        className="w-full max-w-md p-3 mb-4 text-black rounded-lg shadow-md focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white"
      />
      <button
        onClick={handleButtonClick}
        className="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded-lg shadow-md transition duration-300"
      >
        Convert to Speech
      </button>
      {audioUrl && (
        <audio controls autoPlay src={audioUrl} className="mt-6 w-full max-w-md" />
      )}
    </div>
  );
}