import Home from "./pages/Home";
import Dashboard from "./pages/Dashboard";
import { useState } from "react";

export default function App() {
  const [result, setResult] = useState(null);
  const [uploadedFile, setUploadedFile] = useState(null); // optional, for preview

  return (
    <>
      {result ? (
        <Dashboard
          result={result}
          uploadedFile={uploadedFile} // pass file to Dashboard if needed
          setResult={setResult}      // optional: allow going back/reset
        />
      ) : (
        <Home
          setResult={setResult}
          setUploadedFile={setUploadedFile} // track uploaded file
        />
      )}
    </>
  );
}