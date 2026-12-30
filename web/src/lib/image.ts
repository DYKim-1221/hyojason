const MAX_WIDTH = 1600;
const MAX_HEIGHT = 8000;
const SMALL_BYTES = 1_000_000;

/** Shrinks a large photo before uploading. Returns the original if this browser can't open it. */
export async function shrinkImage(file: Blob): Promise<Blob> {
  try {
    const image = await createImageBitmap(file);
    const scale = Math.min(1, MAX_WIDTH / image.width, MAX_HEIGHT / image.height);
    if (scale === 1 && file.size < SMALL_BYTES) return file;
    const canvas = document.createElement("canvas");
    canvas.width = Math.round(image.width * scale);
    canvas.height = Math.round(image.height * scale);
    canvas.getContext("2d")?.drawImage(image, 0, 0, canvas.width, canvas.height);
    const jpeg = await new Promise<Blob | null>((resolve) =>
      canvas.toBlob(resolve, "image/jpeg", 0.9),
    );
    return jpeg ?? file;
  } catch {
    return file;
  }
}
