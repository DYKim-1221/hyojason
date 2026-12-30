import createClient from "openapi-fetch";
import type { components, paths } from "./schema";

type Schemas = components["schemas"];
export type Message = Schemas["Assessment"];
export type Verdict = Schemas["Verdict"];

type ErrorCode = Schemas["ErrorBody"]["code"] | "offline" | "too_large" | "unknown";

export class ApiError extends Error {
  constructor(readonly code: ErrorCode) {
    super(code);
  }
}

const client = createClient<paths>();

export async function checkMessage(image: Blob): Promise<Message> {
  const form = new FormData();
  form.append("image", image);
  const request = client.POST("/api/messages", {
    body: { image: "" }, // replaced by the form, which the generated types can't express
    bodySerializer: () => form,
  });
  const { data, error, response } = await request.catch(() => {
    throw new ApiError("offline");
  });
  if (data) return data;
  if (response.status === 413) throw new ApiError("too_large");
  throw new ApiError(error?.code ?? "unknown");
}
