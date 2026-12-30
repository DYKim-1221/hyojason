import { type ReactNode, useEffect, useRef } from "react";
import { useNavigationType } from "react-router";
import styles from "./Screen.module.css";

type Props = {
  children: ReactNode;
  /** Buttons that stay at the bottom, within reach of a thumb. */
  actions?: ReactNode;
  /** The left side of the top bar. */
  start?: ReactNode;
  /** The right side of the top bar. */
  end?: ReactNode;
  /** Gray, for screens made of cards. */
  gray?: boolean;
};

export function Screen({ children, actions, start, end, gray }: Props) {
  const isBack = useNavigationType() === "POP";
  const main = useRef<HTMLElement>(null);
  useEffect(() => {
    // Start screen readers at the top of the new screen, unless it has focused a field itself.
    if (!main.current?.contains(document.activeElement)) main.current?.focus();
  }, []);
  const names = [styles.screen, gray && styles.gray, isBack ? styles.fade : styles.enter];
  return (
    <main ref={main} tabIndex={-1} className={names.filter(Boolean).join(" ")}>
      {(start || end) && (
        <header className={styles.bar}>
          {start ?? <span />}
          {end}
        </header>
      )}
      <div className={styles.body}>{children}</div>
      {actions && <footer className={styles.actions}>{actions}</footer>}
    </main>
  );
}

export function Heading({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <div className={styles.heading}>
      <h1>{title}</h1>
      {children && <p>{children}</p>}
    </div>
  );
}
