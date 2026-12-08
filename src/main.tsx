import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { BrowserRouter } from 'react-router-dom';
import '@fontsource-variable/fraunces';
import '@fontsource-variable/plus-jakarta-sans';
import './index.css';
import App from './App';

// Hapus key auth lama (localStorage) yang mungkin masih tersimpan
// dari versi sebelumnya — mencegah bypass auth dari session lama.
localStorage.removeItem('tpq-admin-auth');
localStorage.removeItem('tpq-data-v3');

createRoot(document.getElementById('root')!).render(
    <StrictMode>
        <BrowserRouter>
            <App />
        </BrowserRouter>
    </StrictMode>,
);
