import type { Verdict } from "../api/client";
import { Hand } from "./Hand";
import styles from "./VerdictMark.module.css";

const POSES = { scam: "open", unsure: "point", ordinary: "thumb", unread: "point" } as const;

export function VerdictMark({ verdict }: { verdict: Verdict }) {
  return (
    <span className={`${styles.mark} ${styles[verdict]}`}>
      <Hand pose={POSES[verdict]} motion="pop" />
    </span>
  );
}
