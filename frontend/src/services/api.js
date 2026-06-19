// frontend/src/services/api.js
import axios from 'axios';

const api = axios.create({
  // Point this to your Flask development server
  baseURL: 'http://127.0.0.1:5000/api', 
  headers: {
    'Content-Type': 'application/json'
  }
});

// We will add JWT interceptors here later when we build the Login flow
// api.interceptors.request.use(...)

export default api;