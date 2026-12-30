import { ApiError, type Verdict } from "../api/client";

/** The first thing a parent reads. */
export const HEADLINES: Record<Verdict, { title: string; advice: string }> = {
  scam: {
    title: "누르지 마세요.\n사기 같아요",
    advice: "답장도, 전화도 하지 마세요.",
  },
  unsure: {
    title: "잠깐만요.\n확실하지 않아요",
    advice: "자녀에게 확인할 때까지 누르지 마세요.",
  },
  ordinary: {
    title: "평범한 문자\n같아요",
    advice: "그래도 링크를 누르거나 돈, 인증번호를 보내기 전에는 자녀에게 물어보세요.",
  },
  unread: {
    title: "문자를\n읽지 못했어요",
    advice: "문자 화면이 맞는지 봐 주세요. 맞으면 누르지 말고 자녀에게 보여 주세요.",
  },
};

const ERRORS: Record<ApiError["code"], string> = {
  offline: "인터넷 연결을 확인해 주세요.",
  invalid_input: "사진을 다시 골라 주세요.",
  invalid_image: "열 수 없는 사진이에요. 화면을 캡처해서 올려 주세요.",
  too_large: "사진이 너무 커요. 화면을 캡처해서 올려 주세요.",
  unknown: "문제가 생겼어요. 잠시 뒤에 다시 해 주세요.",
};

export const errorText = (error: Error) =>
  ERRORS[error instanceof ApiError ? error.code : "unknown"];
