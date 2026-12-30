# State

- 2026-11-23: repo set up (engine + kit copied from frontend-decoded, publish scripts, post-reel workflow, site builder).
- 2026-11-24: Season 1 rendered, all 30 reels (30-45 s, notebook look). videos/ + covers/ + publish/queue.json built (30 waiting).
  E01 = W3 look, E16 = T1; the rest are NB specs (engine/nbspec.py -> webreels/_kit/nb.js).
  Per-episode flow: spec.py -> Speko TTS (Fenrir 1.2) -> transcribe (word_timestamps) for scene starts -> python3 -m engine.ep prep ID raw.wav anchors -> python3 -m engine.cuecheck ID -> queue.
- 2026-12-29: 14 company interview reels (X11-X15, X17-X23, X25, X28) queued ahead of S2E02, built with engine/iex.py. Focus: company, rounds, style, questions; no verdicts or candidate story.
  X24 (Groww) and X27 (Meesho): unverified sources, covers say INTERVIEW PREP, EP late=True puts them after waiting episodes.
  Captions live in EP['caption']. build_queue.py keeps the existing order of X reels in the queue.
- Next: notes pages (notes/eps/s1eNN.md + .js, EP asked/similar lists) and site; push once the GitHub repo is reachable; IG secrets for @tech.explained.dsa.

## Open decisions
- Instagram handle: @tech.explained.dsa (decided; separate page).
- Posting slot: 14:00 IST daily (decided 2026-12-30; early crons + wait, see post-reel.yml).
- Netlify project name / URL (config.py SITE_URL).

## Seasons
- S1 ₹10-15 LPA patterns (arrays, hashing, two pointers, sliding window, prefix sums, binary search, stack)
- S2 ₹20-30 LPA (monotonic stack, intervals, heaps/top-K, linked lists, greedy, backtracking)
- S3 ₹30-50 LPA (trees, BFS/DFS, topo sort, Dijkstra, union-find, tries)
- S4 ₹50 LPA+ (DP)

## Analogies used (don't reuse for a different concept)
- (none yet)
