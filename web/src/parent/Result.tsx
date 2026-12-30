import { useNavigate } from "react-router";
import type { Message } from "../api/client";
import { Button } from "../ui/Button";
import { BackButton } from "../ui/icons";
import { rise } from "../ui/motion";
import { Heading, Screen } from "../ui/Screen";
import { VerdictMark } from "../ui/VerdictMark";
import { HEADLINES } from "./copy";
import styles from "./parent.module.css";

export function Result({ message }: { message: Message }) {
  const navigate = useNavigate();
  const { title, advice } = HEADLINES[message.verdict];
  return (
    <Screen
      start={<BackButton to="/" label="뒤로" />}
      actions={<Button onClick={() => navigate("/")}>알겠어요</Button>}
    >
      <article className={styles.result}>
        <div className={styles.verdict}>
          <VerdictMark verdict={message.verdict} />
          <Heading title={title}>{advice}</Heading>
        </div>
        {message.summary && (
          <section {...rise(1)}>
            <h2>무슨 말이냐면</h2>
            <p>{message.summary}</p>
          </section>
        )}
        {message.reasons.length > 0 && (
          <section {...rise(2)}>
            <h2>왜냐하면</h2>
            <ol className={styles.reasons}>
              {message.reasons.map((reason) => (
                <li key={reason.ko}>{reason.ko}</li>
              ))}
            </ol>
          </section>
        )}
      </article>
    </Screen>
  );
}
