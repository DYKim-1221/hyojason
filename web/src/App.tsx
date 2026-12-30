import { useState } from "react";
import { Navigate, Route, Routes, useNavigate } from "react-router";
import type { Message } from "./api/client";
import { Home } from "./parent/Home";
import styles from "./parent/parent.module.css";
import { Result } from "./parent/Result";
import { Review } from "./parent/Review";

export function App() {
  const [image, setImage] = useState<Blob | null>(null);
  const [message, setMessage] = useState<Message | null>(null);
  const navigate = useNavigate();

  const review = (chosen: Blob) => {
    setImage(chosen);
    navigate("/review");
  };
  const showResult = (checked: Message) => {
    setMessage(checked);
    navigate("/result", { replace: true });
  };
  return (
    <div className={styles.large}>
      <Routes>
        <Route index element={<Home onChoose={review} />} />
        {image && <Route path="review" element={<Review image={image} onResult={showResult} />} />}
        {message && <Route path="result" element={<Result message={message} />} />}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </div>
  );
}
