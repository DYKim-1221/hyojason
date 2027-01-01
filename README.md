# Hyojason (효자손)

A second look at suspicious texts, for parents in Korea.

![Three phone screens in Korean: choosing a screenshot of a text, confirming it, and the answer that it looks like a scam](docs/screens.webp)

"Your parcel is on hold." "Mom, I broke my phone." Scam texts in Korea look like the ordinary ones that arrive
every day. When a parent isn't sure, they ask their child, who is at work. Hyojason answers first:

1. The parent picks a screenshot of the text.
2. Claude reads it and explains it in plain Korean: what it wants, whether it looks like a scam, and why.

A *hyojason* is a wooden back scratcher. The word means "a devoted child's hand". Texts in English work too, for
parents who live abroad.

## How a text is judged

The person who writes the input wants the app to be wrong, so it doesn't rely on any single part.

- **Claude** calls it `scam`, `unsure` or `ordinary` ([prompt](server/hyojason/scam/prompt.md)). It gets the text as
  untrusted data, has no tools, and can only fill in a fixed form.
- **[Rules](server/hyojason/scam/rules.py)** look for what code can check. A Korean text names its sender in
  brackets, as in `[대한통운]`, so a link that doesn't belong to that sender is a red flag. They can turn `ordinary`
  into `unsure` and nothing else, because no list of real addresses is complete enough to call something a scam.
  Links are judged by their address and never opened.
- **The screen** never says "safe". Even for an ordinary text, it says to ask a son or daughter before tapping a
  link, paying, or sending a code. If a picture can't be read, it says so.

## Run it

You need [uv](https://docs.astral.sh/uv/), Node 24 and a [Claude API key](https://platform.claude.com/settings/keys).

```
cp server/.env.example server/.env      # then put the key into it
cd web && npm ci && npm run build
cd ../server && uv run uvicorn hyojason.main:create_app --factory
```

Open http://localhost:8000. There are no accounts and no limits yet, so keep it on your own computer.

## Develop

```
server/                  FastAPI
  hyojason/scam/         detector.py combines Claude's verdict with the rules. Start here.
  tests/                 run without a key. Claude is replaced by a stand-in.
web/                     React, TypeScript, Vite
  src/parent/            the three screens
  src/api/schema.d.ts    generated from the server by `npm run api`, so that the two can't drift apart
```

CI runs these checks:

```
cd server && uv run ruff check && uv run mypy && uv run pytest
cd web && npm run check && npm run build && npm run e2e
```

## Status

This is the first version, and it is growing in small steps. [DEVLOG.md](DEVLOG.md) says what was added each day and
what is needed next. How often Claude is right hasn't been measured yet, and the text and answer in the picture above
are made up.

The typeface is [Pretendard](https://github.com/orioncactus/pretendard) (SIL Open Font License 1.1).
