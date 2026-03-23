// frontend/src/services/api.js
import axios from "axios";

// Create Axios instance
const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
  timeout: 10000, // 10 seconds timeout
});

// Function to predict image
export const predictImage = async (file) => {
  try {
    const formData = new FormData();
    formData.append("file", file);

    const res = await API.post("/predict", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });

    return res.data;
  } catch (err) {
    console.error("API Error:", err);
    throw err; // throw to handle in component
  }
};

export default API;