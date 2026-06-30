import LandingPage from "./pages/LandingPage";

import { useState } from "react"
import ReadingPage from "./pages/ReadingPage";

function App() {
  const [success, setSuccess] = useState(false);
  const [imageCount, setImageCount] = useState(false);
  const [script, setScript] = useState(false);
  const [baseUrl, setBaseUrl] = useState("");
  const [url, setUrl] = useState("");

  const handleSubmit = async () => {
    try {
      const res = await fetch("http://localhost:8000/translate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ "imgUrl": url })
      });

      const data = await res.json();
      setBaseUrl(url.substring(0, url.lastIndexOf("/") + 1));
      setImageCount(data.image_count);
      setScript(data.script);
      setSuccess(data.success);
    } catch (err) {
      console.error("Error:", err)
    }
  }


  return success ?
    <ReadingPage baseUrl={baseUrl} imageCount={imageCount} script={script} /> :
    <LandingPage url={url} setUrl={setUrl} handleSubmit={handleSubmit}/>
}

export default App
