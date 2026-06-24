import axios from "axios";

const API = "http://localhost:8000";

export const uploadPdf = (file) => {
  const formData = new FormData();
  formData.append("file", file);

  return axios.post(`${API}/upload`, formData);
};

export const askQuestion = (question) => {
  return axios.post(`${API}/chat`, {
    question,
  });
};