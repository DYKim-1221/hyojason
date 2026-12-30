import { useLocation, useNavigate } from "react-router";
import styles from "./icons.module.css";

/** Goes back, or to `to` when the screen was opened directly. */
export function BackButton({ to, label }: { to: string; label: string }) {
  const navigate = useNavigate();
  const isFirstScreen = useLocation().key === "default";
  const goBack = () => (isFirstScreen ? navigate(to, { replace: true }) : navigate(-1));
  return (
    <button type="button" className={styles.button} aria-label={label} onClick={goBack}>
      <svg className={styles.icon} viewBox="0 0 24 24" aria-hidden="true">
        <path d="M15 5l-7 7 7 7" strokeWidth={2} />
      </svg>
    </button>
  );
}
