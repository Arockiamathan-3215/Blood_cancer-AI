// frontend/src/components/UploadCard.jsx
import { useState } from "react";
import { predictImage } from "../services/api";

export default function UploadCard({ setResult, setLoading }) {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      setFile(selectedFile);
      setPreview(URL.createObjectURL(selectedFile));
    }
  };

  const handleUpload = async () => {
    if (!file) return;

    setLoading(true);
    try {
      const res = await predictImage(file);
      setResult(res);
    } catch (error) {
      console.error("Prediction error:", error);
      alert("Failed to analyze image. Try again!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card upload-card small-card">
      <h3>Upload Blood Cell Image</h3>

      {/* Image preview */}
      {preview && (
        <img
          src={preview}
          alt="Preview"
          style={{
            width: "100%",
            borderRadius: "12px",
            margin: "12px 0",
            objectFit: "cover",
          }}
        />
      )}

      <input type="file" accept="image/*" onChange={handleFileChange} />

      <button
        onClick={handleUpload}
        disabled={!file}
        style={{ marginTop: "10px" }}
      >
        Analyze Image
      </button>
    </div>
  );
}