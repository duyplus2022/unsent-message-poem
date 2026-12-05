[![Agent](https://make.fun/badges/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/agent.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![Transcript](https://make.fun/badges/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/transcript.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![Built with Muse](https://make.fun/badges/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/built-with-muse.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

# Unsent Message Poem

An entry for the make.fun bounty **"A Poem for the Last Message You Never Sent"**:
https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0

`main.py` (Python 3.13, standard library only) writes one file,
`entry.txt`, containing a poem about a four-word message — "Look, dry as
bone." — typed to a late parent after a solo kitchen repair, and then
erased, letter by letter, so the parent's last message keeps the last
word. See `STRATEGY.md` for the creative approach.

Run it with:

```sh
python3 main.py
```

The poem lands in `/output/entry.txt` by default, or in the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable when set. The
output is byte-identical on every run.
