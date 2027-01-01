# Development log

Hyojason is released in small steps, so that each one can be read and tried on its own. Newest first.

- [x] Explain a screenshot of a text in Korean
- [ ] Rules that don't depend on AI
- [ ] A demo that runs in the browser
- [ ] A parent and a child, connected by a private link
- [ ] A list of past texts, and ways to delete them
- [ ] The child's answer on the parent's screen
- [ ] Notifications
- [ ] Settings, daily limits and a privacy page
- [ ] One command, PostgreSQL and a Docker image
- [ ] Easy to start, and easy to pass on in KakaoTalk
- [ ] Claude's verdicts, measured on the labeled texts
- [ ] A server on the internet
- [ ] The first families

## Day 3 · January 1, 2027

<img src="docs/log/day-03.webp" width="559" alt="Before and after: the first reason now names the fake address, and the real one, cjlogistics.com">

**Added**

- A check that doesn't depend on Claude: when a link has a company's name in an address that isn't the company's,
  the answer says so and shows the real one. It knows Korea's big couriers, banks and card companies, and some
  from elsewhere. No link is ever opened.
- The check can turn "ordinary" into "unsure" and nothing else, because no list of real addresses is complete.
- Texts in Korea start with the sender's name in brackets. When a text says "[대한통운]" but its link goes somewhere
  else, that is now a reason to doubt it. So is a fine or another government notice whose link doesn't end in
  go.kr.

**Needed next**

- Links that hide where they go, such as bit.ly

## Day 2 · December 31, 2026

<img src="docs/log/day-02.webp" width="820" alt="Yesterday a text in English, today one in Korean, and the answer about it">

**Added**

- The app is now for parents in Korea, where it is easier to find the first families to try it. Texts in English
  still work.
- Claude is told what scams look like there: a parcel on hold, a fine, a child with a broken phone, a number to
  call about a payment you never made. It also learns that "[국외발신]" means that a text was sent from abroad.

**Needed next**

- The real addresses of Korean companies, so that a fake one can be named

## Day 1 · December 30, 2026

**Added**

- The parent picks a screenshot of a text, and confirms that it is the right one. Nothing is sent before that.
- Claude explains it in Korean, and says whether it looks like a scam and why.
- Without internet, or when the picture can't be read, the screen says so and what to do next.

**Needed next**

- A way to try it without installing anything
- A check of the links in a text that doesn't depend on Claude
