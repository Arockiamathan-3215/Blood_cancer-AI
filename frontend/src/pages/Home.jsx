import { useState } from "react";
import Navbar from "../components/Navbar";
import UploadCard from "../components/UploadCard";
import ResultCard from "../components/ResultCard";
import Loader from "../components/Loader";
import InsightCard from "../components/InsightCard";

import hero from "../assets/hero.jpg";
import cell1 from "../assets/cell1.jpg";
import cell2 from "../assets/cell2.jpg";
import cell3 from "../assets/cell3.jpg";

export default function Home() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState(null);

  const insights = [
    {
      image: cell1,
      title: "Benign Cells",
      text: "Non-cancerous cells with normal growth patterns."
    },
    {
      image: cell2,
      title: "Early Detection",
      text: "Detecting cancer early significantly improves survival rates."
    },
    {
      image: cell3,
      title: "AI Diagnosis",
      text: "AI detects microscopic abnormalities beyond human vision."
    }
  ];

  return (
    <div className="container">
      <Navbar />

      {/* HERO SECTION */}
      <section className="hero">
        <div className="hero-text">
          <h1>AI-Based Blood Cancer Detection</h1>
          <p>
            Upload microscopic blood images and get instant 
            <span className="highlight"> AI-powered diagnosis</span>.
          </p>
        </div>

        <img src={hero} alt="blood cells" className="hero-img" />
      </section>

      {/* UPLOAD SECTION */}
      <section className="section">
        <UploadCard
          setResult={setResult}
          setLoading={setLoading}
          setUploadedFile={setUploadedFile} // pass file for preview
        />
      </section>

      {/* LOADER OVERLAY */}
      {loading && <Loader />}

      {/* RESULT */}
      {result && (
        <section className="section">
          <ResultCard result={result} image={uploadedFile && URL.createObjectURL(uploadedFile)} />
        </section>
      )}

      {/* INSIGHTS */}
      <section className="insights">
        <h2>Medical Insights</h2>
        <div className="insight-grid">
          {insights.map((item, index) => (
            <InsightCard
              key={index}
              image={item.image}
              title={item.title}
              text={item.text}
            />
          ))}
        </div>
      </section>
    </div>
  );
}