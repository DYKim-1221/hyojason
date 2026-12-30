import { expect, type Page, test } from "@playwright/test";

const HOME = "캡처만 보여 주세요";

const chooseScreenshot = (page: Page) =>
  page.setInputFiles("input[type=file]", "public/icon-192.png");

test("a screenshot is explained in Korean", async ({ page }) => {
  await page.goto("/");
  await chooseScreenshot(page);
  await expect(page.getByAltText("고른 캡처")).toBeVisible();
  await page.getByRole("button", { name: "네, 봐 주세요" }).click();
  await expect(page.getByRole("heading", { name: "사기 같아요" })).toBeVisible();
  await expect(page.getByText("택배를 못 보낸다고 해요")).toBeVisible();
  await page.getByRole("button", { name: "알겠어요" }).click();
  await expect(page.getByText(HOME)).toBeVisible();
});

test("nothing is sent until the parent confirms the screenshot", async ({ page }) => {
  const requests: string[] = [];
  page.on("request", (request) => request.method() === "POST" && requests.push(request.url()));
  await page.goto("/");
  await chooseScreenshot(page);
  await page.getByRole("button", { name: "다시 고르기" }).click();
  await expect(page.getByText(HOME)).toBeVisible();
  expect(requests).toEqual([]);
});

test("Back never leaves the app", async ({ page }) => {
  await page.goto("/");
  await chooseScreenshot(page);
  await expect(page.getByText("이 캡처가 맞아요?")).toBeVisible();
  await page.goBack();
  await expect(page.getByText(HOME)).toBeVisible();

  await chooseScreenshot(page);
  await page.getByRole("button", { name: "네, 봐 주세요" }).click();
  await expect(page.getByRole("heading", { name: "사기 같아요" })).toBeVisible();
  await page.goBack();
  await expect(page.getByText(HOME)).toBeVisible();
});

test("a result that arrives after Back doesn't interrupt", async ({ page }) => {
  await page.goto("/");
  await chooseScreenshot(page);
  const answered = page.waitForResponse("**/api/messages");
  await page.getByRole("button", { name: "네, 봐 주세요" }).click();
  await expect(page.getByText("문자를 읽고 있어요")).toBeVisible();
  await page.goBack();
  await answered;
  await expect(page.getByText(HOME)).toBeVisible();
});

test("without internet, the parent is told and can try again", async ({ page }) => {
  await page.goto("/");
  await chooseScreenshot(page);
  await page.context().setOffline(true);
  await page.getByRole("button", { name: "네, 봐 주세요" }).click();
  await expect(page.getByRole("alert")).toHaveText("인터넷 연결을 확인해 주세요.");

  await page.context().setOffline(false);
  await page.getByRole("button", { name: "네, 봐 주세요" }).click();
  await expect(page.getByRole("heading", { name: "사기 같아요" })).toBeVisible();
});

test("large letters fit a small phone", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 568 });
  await page.goto("/");
  await chooseScreenshot(page);
  await page.getByRole("button", { name: "네, 봐 주세요" }).click();
  await expect(page.getByRole("heading", { name: "사기 같아요" })).toBeVisible();
  await page.evaluate(() => {
    document.documentElement.style.zoom = "1.5";
  });
  const overflow = () =>
    page.evaluate(() => {
      const { scrollWidth, clientWidth } = document.documentElement;
      return scrollWidth - clientWidth;
    });
  await expect.poll(overflow).toBe(0); // the screen may still be sliding in
});
