import type { ComponentProps } from "react";
import styles from "./Button.module.css";

type Look = { variant?: "primary" | "soft" };

export function Button({
  variant = "primary",
  ...props
}: Look & Omit<ComponentProps<"button">, "className">) {
  return <button type="button" className={`${styles.button} ${styles[variant]}`} {...props} />;
}

/** A file input that looks like a button. */
export function ImageButton({
  onSelect,
  children,
}: {
  onSelect: (image: Blob) => void;
  children: string;
}) {
  return (
    <label className={`${styles.button} ${styles.primary} ${styles.file}`}>
      {children}
      <input
        type="file"
        accept="image/*"
        onChange={(event) => {
          const file = event.target.files?.[0];
          event.target.value = ""; // so that choosing the same file again is a change
          if (file) onSelect(file);
        }}
      />
    </label>
  );
}
