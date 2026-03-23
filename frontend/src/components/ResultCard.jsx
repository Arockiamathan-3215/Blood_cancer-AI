// frontend/src/components/ResultCard.jsx
import React from "react";

export default function ResultCard({ result, image }) {
  if (!result) return null;

  const { prediction, confidence } = result;

  return (
    <div className="card result-card small-card">
      {/* Optional image preview */}
      {image && (
        <img
          src={image}
          alt="Uploaded Blood Sample"
          style={{
            width: "100%",
            borderRadius: "12px",
            marginBottom: "12px",
            objectFit: "cover",
          }}
        />
      )}

      <h2 style={{ fontSize: "18px", marginBottom: "6px" }}>Prediction</h2>
      <h1 style={{ fontSize: "28px", color: "#ff4b2b", margin: "8px 0" }}>
        {prediction}
      </h1>

      <p style={{ marginBottom: "8px" }}>
        Confidence: {(confidence * 100).toFixed(2)}%
      </p>

      {/* Confidence bar */}
      <div className="progress-bar small">
        <div
          className="progress"
          style={{ width: `${confidence * 100}%` }}
        ></div>
      </div>
    </div>
  );
}