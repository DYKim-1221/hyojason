import styles from "./Hand.module.css";

type Pose = "open" | "point" | "thumb";
type Motion = "wave" | "scratch" | "pop";

const FINGERS = {
  open: "M42 66 36 34M54 62 52.5 21M67 62 69.5 22M78.5 67 86 36M44 82 22 62",
  point: "M42.3 68 40 18",
  thumb: "M47 64C49 48 58.5 42 58 26",
};

/** The wooden hand that the app is named after: a hyojason, a Korean back scratcher. */
export function Hand({ pose, motion }: { pose: Pose; motion?: Motion }) {
  return (
    <svg viewBox="0 0 120 120" aria-hidden="true" className={motion && styles[motion]}>
      <path d="M52.5 94h15l14 400h-43z" fill="#c98a45" />
      <rect x="46.5" y="91" width="27" height="8.5" rx="4.25" fill="#9c6227" />
      <path
        d={FINGERS[pose]}
        fill="none"
        stroke="#f4c27c"
        strokeWidth="12.5"
        strokeLinecap="round"
      />
      {pose === "thumb" ? (
        <path d="M52 47h12v5h17v44H51c-10 0-16-6-16-16V67c0-10 7-16 17-20z" fill="#f4c27c" />
      ) : (
        <path
          d="M35.7 66c0-7 4-10 10-10h29c6 0 10.3 3 10.3 10v9c0 13-10 21-24.6 21S35.7 88 35.7 75z"
          fill="#f4c27c"
        />
      )}
      <g fill="none" stroke="#d99a4e" strokeWidth="2.6" strokeLinecap="round">
        {pose === "open" && <path d="M47 77c6-6 16-8 27-5M50 86.5c7 3 15 2 21-3.5" />}
        {pose === "point" && (
          <>
            <path
              d="M50.5 68V56.5a6 6 0 0 1 12 0V68M62.5 68V57.5a5.8 5.8 0 0 1 11.6 0V68M74.1 68V61a5.3 5.3 0 0 1 10.6 0v5"
              fill="#f4c27c"
            />
            <path d="M53 73.5 65 70.7a6.4 6.4 0 0 1 3 12.4L54 86.5" />
          </>
        )}
        {pose === "thumb" && (
          <path
            d="M62 46h22a6.7 6.7 0 0 1 0 13.4H62M62 59.4h24.5a6.6 6.6 0 0 1 0 13.2H62M62 72.6h22a6.2 6.2 0 0 1 0 12.4H62M62 85h16.5a5.7 5.7 0 0 1 0 11.4H62"
            fill="#f4c27c"
          />
        )}
      </g>
    </svg>
  );
}
