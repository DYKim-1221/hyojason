import type { CSSProperties } from "react";

/** Props that make an element slide in, after those with a lower order. */
export const rise = (order: number) => ({
  className: "rise",
  style: { "--order": order } as CSSProperties,
});
