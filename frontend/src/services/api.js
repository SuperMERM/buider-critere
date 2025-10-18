import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const validatePositioning = async (caseId, croixPosition, diaphragmePosition) => {
  try {
    const response = await api.post('/api/student/validate', {
      caseId,
      croixPosition,
      diaphragmePosition,
    });
    return response.data;
  } catch (error) {
    console.error('Erreur validation:', error);
    throw error;
  }
};

export default api;