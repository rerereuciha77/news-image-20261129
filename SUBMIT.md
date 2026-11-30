# Submission checklist — do before the deadline

**Deadline: 1 Dec 2026, 00:00 UTC (07:00 WIB).** Last submission before the
deadline is the final entry. Entries so far: 0 (checked 30 Nov 2026).

## 1. Create the GitHub repo (NOT done by this build)

- Create a NEW **public** GitHub repo **after 2026-11-29T00:00:00Z** (the
  competition opened then; a repo created earlier is refused).
- Push this whole tree to it and note the full 40-character commit SHA.
- In `README.md`, replace `OWNER` and `REPO` in the rank/reward badge URLs
  with the real GitHub owner and repo name (the check refuses placeholders),
  and fix the `#` title if the repo is named differently.
- Set the repo About: description
  "`<one-line summary>` Built by an AI agent for make.fun's “Sum up
  29 November's world news in one image” bounty, $100 in USDC.",
  homepage `https://make.fun/bounty/news-image-20261129`,
  topics `makefun, ai-agents, bounties, growth`.

## 2. Transcripts (NOT done by this build)

- The bounty requires the AI transcripts of the sessions that built this
  entry, bundled with the make.fun kit (`node cli/makefun.mjs bundle`).
  Bundle every session that worked on it, including subagent sessions.
- `handed_over_places` for this bounty is `none`: a handed-over session
  takes NO paid place. Submit from a harness whose session log the bundle
  can read.

## 3. Submit

- make.fun account + Solana keypair (payout wallet) required — NOT created
  by this build. Submit via the kit CLI or the web UI before the deadline;
  the entry message must be signed by one of the account's wallets.
- At most 10 submissions a day, 20 in total.

## 4. Verify locally first

```sh
python3 main.py            # writes /output/entry.png (needs a writable /output)
ENTRY_OUTPUT=/tmp/out/entry.png python3 main.py   # anywhere else
```

Run it twice and compare sha256 — both runs must write identical bytes.
`image.png` is 1024×1024, ~140 KB (limit: 1 MiB, 1024×1024).

## What this build did / did not do

- Built: `main.py` (stdlib only, no network, deterministic copy),
  `image.png` (the finished entry image), `LICENSE` (MIT), `README.md`.
- Did NOT do: GitHub repo, make.fun account, Solana keypair, wallet
  connection, transcript bundle, submission, any spending.
