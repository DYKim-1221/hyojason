import { useMutation } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import { useNavigate } from "react-router";
import { checkMessage, type Message } from "../api/client";
import { shrinkImage } from "../lib/image";
import { Button } from "../ui/Button";
import { Dots } from "../ui/Dots";
import { Hand } from "../ui/Hand";
import { BackButton } from "../ui/icons";
import { Heading, Screen } from "../ui/Screen";
import { errorText } from "./copy";
import styles from "./parent.module.css";

type Props = { image: Blob; onResult: (message: Message) => void };

/** Shows what is about to be sent, because the wrong photo is easy to tap and can't be taken back. */
export function Review({ image, onResult }: Props) {
  const navigate = useNavigate();
  const check = useMutation({
    mutationFn: async () => checkMessage(await shrinkImage(image)),
  });
  // Not called if the parent has left this screen.
  const send = () => check.mutate(undefined, { onSuccess: onResult });

  if (check.isPending || check.isSuccess) return <Reading image={image} />;
  return (
    <Screen
      start={<BackButton to="/" label="뒤로" />}
      actions={
        <>
          <Button onClick={send}>네, 봐 주세요</Button>
          <Button variant="soft" onClick={() => navigate(-1)}>
            다시 고르기
          </Button>
        </>
      }
    >
      <Heading title="이 캡처가 맞아요?" />
      {check.isError && (
        <p className={styles.error} role="alert">
          {errorText(check.error)}
        </p>
      )}
      <Preview image={image} />
    </Screen>
  );
}

function Reading({ image }: { image: Blob }) {
  return (
    <Screen>
      <div className={styles.reading} role="status">
        <div className={styles.scratched}>
          <Preview image={image} />
          <Hand pose="open" motion="scratch" />
        </div>
        <Heading title="문자를 읽고 있어요">
          <Dots />
        </Heading>
      </div>
    </Screen>
  );
}

function Preview({ image }: { image: Blob }) {
  const [url, setUrl] = useState("");
  useEffect(() => {
    const created = URL.createObjectURL(image);
    setUrl(created);
    return () => URL.revokeObjectURL(created);
  }, [image]);
  return url && <img className={styles.preview} src={url} alt="고른 캡처" />;
}
