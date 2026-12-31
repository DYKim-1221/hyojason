import { ImageButton } from "../ui/Button";
import { Hand } from "../ui/Hand";
import { Heading, Screen } from "../ui/Screen";
import styles from "./parent.module.css";

export function Home({ onChoose }: { onChoose: (image: Blob) => void }) {
  return (
    <Screen actions={<ImageButton onSelect={onChoose}>캡처 고르기</ImageButton>}>
      <Heading title={"이상한 문자\n왔어요?"}>캡처만 보여 주세요. 사기 같은지 봐 드릴게요.</Heading>
      <div className={styles.hero}>
        <Hand pose="open" motion="wave" />
      </div>
      <p className={styles.footnote}>문자는 AI가 읽어요. 이 앱에는 저장되지 않아요.</p>
    </Screen>
  );
}
