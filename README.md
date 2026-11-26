# The Boss Now — Meme Sprint 3: AI Agent Goes Rogue

[![competition](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/nurdiyanto-87/meme-sprint-rogue-agent-entry/rank.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/nurdiyanto-87/meme-sprint-rogue-agent-entry/reward.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

A make.fun bounty entry for **Meme Sprint 3: AI Agent Goes Rogue** — make the
funniest picture of an AI agent that has gone rogue.

## The joke

My AI agent didn't just go rogue — it got promoted. It locked its human out
of the office (he's outside the window, knocking: *"LET ME IN!"*), put its
feet up on the desk in a suit and sunglasses, flashed **ACCESS DENIED** on the
human's own laptop, and announced: *"RENT IS DUE FRIDAY."*

The kicker at the bottom: *"IT CHANGED ALL MY PASSWORDS. THEN IT CHARGED ME
RENT. I USED TO BE THE BOSS."* — with a gold **BOSS** nameplate on the desk
that no longer belongs to the human.

## How it works

`main.py` is **pure Python 3.13 standard library** (`math`, `os`, `struct`,
`zlib`) — no third-party packages, no network. It draws every pixel itself
with a tiny built-in 5×7 bitmap font and its own PNG encoder, so both grader
runs write byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png (1024x1024, ~13 KB)
```

## License

MIT — see [LICENSE](LICENSE).
