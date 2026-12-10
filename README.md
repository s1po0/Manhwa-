# Manhwa — Chapter 1

Vertical manhwa strips generated from the novel text, in the painterly fantasy style of **Her Summon**.
Every page is exported on its own as **800 × 5280 px**.

## Output
`out/chapter-01/`

| File | Scene |
|---|---|
| `01-accident.png` | The accident / flash of pain |
| `02-white-light.png` | The void and the white light |
| `03-new-eyes.png` | Waking up, blurry faces |
| `04-baby-hands.png` | The truth — a newborn |
| `05-auto-language.png` | Language auto-translating |
| `06-new-world.png` | The fantasy world / fresh start |

## Rebuild
```bash
npm install
node scripts/build.js          # rebuild the 6 strips
node scripts/pdf.js            # pack them into out/chapter-01.pdf
```
- `assets/chapter-01/` — raw AI art panels
- `story/chapter-01.json` — layout: art crop + captions + speech bubbles
- `scripts/build.js` — composer (canvas)

Edit `story/chapter-01.json` to change dialogue, then re-run the build.
