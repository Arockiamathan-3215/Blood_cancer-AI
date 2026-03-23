// frontend/src/pages/Dashboard.jsx
import React, { useState } from "react";
import Navbar from "../components/Navbar";
import InsightCard from "../components/InsightCard";
import ResultCard from "../components/ResultCard";
import UploadCard from "../components/UploadCard";
import Loader from "../components/Loader";
import api from "../services/api";

export default function Dashboard({ initialResult }) {
  const [latestResult, setLatestResult] = useState(initialResult || null);
  const [uploading, setUploading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState(null);

  const classes = ["Benign", "Pre", "Pro", "Early"];

  const handleFileUpload = async (file) => {
    if (!file) return;
    setUploadedFile(file);
    setUploading(true);

    try {
      const formData = new FormData();
      formData.append("file", file);

      const res = await api.post("/predict", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setLatestResult(res.data);
    } catch (err) {
      console.error("Upload error:", err);
      alert("Failed to analyze image. Try again!");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="container">
      <Navbar />

      <h1 className="dashboard-title">📊 AI Diagnosis Dashboard</h1>

      {/* Upload Card */}
      <UploadCard
        setResult={setLatestResult}
        setLoading={setUploading}
      />

      {uploading && <Loader />}

      {/* Show results only if available */}
      {latestResult && (
        <>
          {/* Main Prediction */}
          <div className="dashboard-main">
            <ResultCard result={latestResult} image={uploadedFile && URL.createObjectURL(uploadedFile)} />
          </div>

          {/* Probability Breakdown */}
          <div className="dashboard-grid">
            {latestResult.probabilities?.map((prob, index) => (
              <div className="card small-card" key={index}>
                <h3>{classes[index]}</h3>
                <p>{(prob * 100).toFixed(2)}%</p>
                <div className="progress-bar small">
                  <div className="progress" style={{ width: `${prob * 100}%` }}></div>
                </div>
              </div>
            ))}
          </div>

          {/* System Info */}
          <div className="dashboard-grid">
            <div className="card small-card">
              <h3>Model</h3>
              <p>Ensemble CNN + XGBoost</p>
            </div>

            <div className="card small-card">
              <h3>Input Type</h3>
              <p>Microscopic Blood Image</p>
            </div>

            <div className="card small-card">
              <h3>Status</h3>
              <p className="status-success">Analysis Complete</p>
            </div>
          </div>

          {/* Medical Insights */}
          <div className="insights">
            <h3>Medical Insights</h3>
            <div className="insight-grid">
              <InsightCard
                image="/src/assets/cell1.jpg"
                title="Benign Cells"
                text="Cells appear normal with no cancerous indicators."
              />
              <InsightCard
                image="/src/assets/cell2.jpg"
                title="Early Stage"
                text="Early signs of abnormality detected. Monitor closely."
              />
              <InsightCard
                image="/src/assets/cell3.jpg"
                title="Prognosis Info"
                text="Advanced cells detected. Immediate consultation advised."
              />
            </div>
          </div>
        </>
      )}

      {!latestResult && !uploading && (
        <div className="center">
          <h2>No Data Available</h2>
          <p>Please upload an image to start analysis.</p>
        </div>
      )}
    </div>
  );
}