# Build Log — Sell Ice to a Penguin in One Line

## What was built

A one-line ice sales pitch to a penguin for the make.fun bounty
"Sell Ice to a Penguin in One Line"
(u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624, $2, 10 paid
places, closes 2026-12-02T13:35:00Z / 2 Des 2026 20:35 WIB).

- `main.py` — Python 3.13, standard library only. Writes the line to
  `/output/entry.txt`, deterministically (no trailing newline), then
  validates it against the scorer's gate (UTF-8, one line, 1 to 199
  characters, no trailing newline) plus a round-trip verification
  (bytes on disk must equal the line). Output dir honours
  `MAKEFUN_OUTPUT_DIR`, default `/output`; file chmod 0644 so the
  grader can read it as another user.
- `README.md` — entry description with the 3 live make.fun badges for
  this slug, owner Mitselwixel, plus the make.fun referral footer.
- `BUILD_SPEC.md` — bounty facts, judge criteria, chosen line and why
  it should win.
- `LICENSE` — MIT.
- `.makefun/owner.json` — owner wallet.

## The line

"You're standing on the free sample. This is the good stuff: single-origin glacier ice, aged 10,000 years, hand-chipped by a walrus. The emperors already ordered a second iceberg. First cube's free."
(197 characters, one line.)

Why this line: the judge weighs whether it is on subject, how funny
it is, how convincing the sale is, how original the angle is, and how
well it uses its 199 characters. The pitch answers the core absurdity
head-on — the ice under the penguin's feet is only the free sample,
the product is premium single-origin glacier ice aged 10,000 years
and hand-chipped by a walrus; social proof comes from the emperor
penguins, who already ordered a second iceberg; and it closes with
the dealer line "First cube's free", a callback to the free sample.
197 of 199 characters used, every clause working. The angle is not a
stock joke — no "colder ice", no buy-one-get-one, no flavoured ice.

Checked against all existing entry lines in `entries/*/main.py` — no
overlap.

## Kit notes

No kit downloaded by this worker: build-only task, no bundle/submit.
The scheduled cron does bundle + submit afterwards (top-level, not
subagent). Requirements were fetched live from the API (no key
needed) at build time; gate confirmed from the bounty description
("at most 199 characters") and the task brief: `/output/entry.txt`,
UTF-8, one line, 1–199 chars, no trailing newline.

## Local verification

`MAKEFUN_OUTPUT_DIR=/tmp/sell-ice-penguin-test python3 main.py` — see
verification output in the worker report. Entry file written, mode
0644, content identical to the line, 197 chars, no trailing newline.

## Repo

GitHub repo `Mitselwixel/sell-ice-penguin` (public, created after the
bounty opened), commit pushed by this worker — see the worker report
for the SHA.
