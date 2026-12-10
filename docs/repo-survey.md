# سەرچاوەی ڕیپۆکان و سکڵەکان — بۆ پرۆژەی مانهوا

> لێکۆڵینەوە بەسەر GitHub، ١٠ی کانوونی یەکەمی ٢٠٢٦ — هەموو ئەستێرەکان و مۆڵەتەکان لە `gh` ەوە وەرگیراون.

---

## بەشی ١ — ڕیپۆکانی مانهوا / وێب توون

### ٥ ڕیپۆی هەرە بەسوود

| ڕیپۆ | ئەستێرە | زمان | مۆڵەت | بۆچی بەسوودە |
|---|---|---|---|---|
| [`AngeloSha/uchiyomi`](https://github.com/AngeloSha/uchiyomi) | 134 | TypeScript | MPL-2.0 | سێرڤەر + ڕیدەری self-hosted، **وێب توون-فرست** (سکرۆلی ستوونی)، PWA، ئۆفلاین، فرە-بەکارهێنەر، یەک `docker-compose`. باشترین نموونەی ئارکیتێکتچەر. |
| [`ogkalu2/comic-translate`](https://github.com/ogkalu2/comic-translate) | 3,033 | Python | Apache-2.0 | وەرگێڕانی ئۆتۆماتیکی کۆمیک/مانهوا بۆ چەند زمان، لەگەڵ **دۆزینەوەی بڵاوبوونەوە (text-bubble detection) + inpainting**. لۆژیکی وەرگێڕان بۆ کوردیش دەگونجێت. |
| [`MechTechnology/SmartStitch`](https://github.com/MechTechnology/SmartStitch) | 144 | Python | MIT | پێکەوەلکاندنی پارچەکانی وێب توون (stitching). بۆ ئامادەکردنی چاپتەر پێویستە. |
| [`mienaiyami/yomikiru`](https://github.com/mienaiyami/yomikiru) | 585 | TypeScript | MIT | ڕیدەری Electron + React بۆ مانهوا/ڕۆمان. **UI/UX ی ڕیدەر**ی باش بۆ فێربوون. |
| [`Suwayomi/Suwayomi-Tsumiru`](https://github.com/Suwayomi/Suwayomi-Tsumiru) | 166 | Dart | MPL-2.0 | ڕیدەری وێب توون بۆ سێرڤەری Suwayomi — بۆ لۆژیکی سەرچاوە (source) و API. |

### ڕیپۆی دیکە کە سوودیان هەیە
- [`Aeonss/BubbleBlaster`](https://github.com/Aeonss/BubbleBlaster) (MIT, 145★) — سڕینەوەی دەقی بڵاوبوونەوە لە مانهوا (بۆ scanlation).
- [`Dapeng960208/AI-Comic-Generator`](https://github.com/Dapeng960208/AI-Comic-Generator) (27★) — چیرۆک → ستۆری‌بۆرد → کۆمیک بە Gemini، لەگەڵ **پشکنینی یەکگرتوویی کارەکتەر**. هیچ مۆڵەتنامەیەک نییە ⚠️.
- [`Murray-Wang/CharaConsist`](https://github.com/Murray-Wang/CharaConsist) (167★, ICCV 2025) — **کارەکتەری یەکگرتوو بە وردی**. ئەمە کێشەی سەرەکی ئێمەیە: وێنەی AI لە مانهوا یەک نین.
- [`bryandlee/naver-webtoon-faces`](https://github.com/bryandlee/naver-webtoon-faces) (291★) — StyleGAN2 لەسەر ڕووخساری وێب توونی نەیڤەر. داتاسێتی ڕووخساری ڕاستەقینەی کۆری.
- [`revfactory/webtoon-harness`](https://github.com/revfactory/webtoon-harness) (MIT, 343★) — هارنێسی Claude Code بە **٢٧ ئەجێنت** کە یەک ئەپیزۆدی وێب توون بەرهەم دەهێنێت (لێکۆڵینەوەی ترێند → سکرۆل ڤیوەر). باشترین نموونەی ئۆرکێستراسیۆن.

---

## بەشی ٢ — سکڵەکان (Agent Skills)

### پێویست بۆ ئێمە — پلەی ١
| سکڵ | ڕیپۆ | ئەستێرە | سوود |
|---|---|---|---|
| `frontend-design` | [`anthropics/skills`](https://github.com/anthropics/skills) | 206,668★ | دیزاینی UI کە وەک قاڵبی AI دەرنەکەوێت — **ڕاستەوخۆ بۆ ڕووکاری کوردی/ڕێسپۆنسیڤ**. |
| `canvas-design` + `theme-factory` + `brand-guidelines` | هەمان | — | سیستەمی ڕەنگ و تایپۆگرافی بۆ برەند و کاڤەر. |
| `taste-skill` | [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill) | 127,923★ | ئارتدایرێکشن + **پشکنینی براوزەر** بۆ ئەوەی UI وەک «AI generic» دەرنەکەوێت. |
| `prompt-master` | [`nidhinjs/prompt-master`](https://github.com/nidhinjs/prompt-master) | 16,793★ | نووسینی پرۆمپتی ورد بۆ وێنە — کەمکردنەوەی تۆکن و دووبارەکردنەوە. |
| `agent-skills` (production) | [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) | 123,961★ | کۆدی production-grade (تێست، ئەکسێسبیلیتی، کارایی). |

### پێویست بۆ ئێمە — پلەی ٢
| سکڵ | ڕیپۆ | سوود |
|---|---|---|
| `nano-banana-image-skill` | [`Emily2040/nano-banana-image-skill`](https://github.com/Emily2040/nano-banana-image-skill) (Apache-2.0) | پرۆمپتکردنی ورد بۆ مۆدێلی وێنە — چیرۆک → پانێل. |
| `comic-skill` | [`huynhcongdac/comic-skill`](https://github.com/huynhcongdac/comic-skill) (MIT) | **کارەکتەری یەکگرتوو**، جلوبەرگ، لێتەرینگ، پانێل + PDF. |
| `gen-comic-skill` | [`AmongFlowers/gen-comic-skill`](https://github.com/AmongFlowers/gen-comic-skill) | دەق → لەیئاوتی پانێل + character sheet + پرۆمپتی وێنەکێشان. |
| `Revayat-Comic-Skill` | [`KiaroSama/Revayat-Comic-Skill`](https://github.com/KiaroSama/Revayat-Comic-Skill) (GPL-3.0) | وەرگێڕانی مانهوا بۆ **فارسی بە RTL** و فۆنتی Vazir. نزیکترین شت بۆ کوردی — تەنها فۆنت و زمان دەگۆڕدرێت. |
| `ai-image-prompts-skill` | [`YouMind-OpenLab/ai-image-prompts-skill`](https://github.com/YouMind-OpenLab/ai-image-prompts-skill) | زیاتر لە ١٠,٠٠٠ پرۆمپتی ئامادە بەپێی ستایل. |

### پێویست بۆ کوردی (باشترین دۆزینەوە)
| ڕیپۆ | ئەستێرە | سوود |
|---|---|---|
| [`sinaahmadi/klpt`](https://github.com/sinaahmadi/klpt) | 120★ | **Kurdish Language Processing Toolkit** — نۆرمالیزەکردن، تۆکنیزەکردن، سپێڵ چێک. پێویستە بۆ دەقی کوردی. |
| [`sinaahmadi/KurdishHunspell`](https://github.com/sinaahmadi/KurdishHunspell) | 44★ | سپێڵ چێکەری کوردی (هونسپێل). |
| [`0xdolan/kurdish`](https://github.com/0xdolan/kurdish) | 38★ | گۆڕینی ژمارە و پیت لە عەرەبی/فارسی بۆ کوردی — بۆ سەرچاوەی دەق. |
| [`Moxammad/Kurdish-Fonts...`](https://github.com/Moxammad/Kurdish-Fonts-kurd-fonts--Unicode-More-than-900) | 7★ | زیاتر لە ٩٠٠ فۆنتی کوردی (Unicode). |
| [`basshelal/Wudooh`](https://github.com/basshelal/Wudooh) | 119★ | ڕێکخستنی پیتەکانی نووسینی عەرەبی بۆ ڕوونی — نموونەی باش بۆ RTL. |

---

## بەشی ٣ — ئەوەی ئێمە پێویستە و نەماندۆزیەوە

1. **RTL + کوردی لە ڕیدەری وێب توون** — هیچ ڕیپۆیەک نییە کە ڕیدەری وێب توون بە کوردی/ڕاست-بۆ-چەپ پشتگیری بکات. ئەمە دەرفەتی ئێمەیە.
2. **پرۆمپتی ستایلی مانهوای کۆری (وەک Solo Leveling)** بە شێوەی ئامادە — تەنها دەبێت خۆمان بنووسین.
3. **دەزگای گشتی بۆ وەرگێڕانی مانهوا بۆ کوردی** — `comic-translate` هەیە بەڵام مۆدێلی وەرگێڕان بۆ کوردی لاوازە.

---

## بەشی ٤ — پێشنیاری ڕێچکە (Roadmap)

```
١. بنیاتنانی پێکهاتەی پڕۆژە (Next.js + Tailwind RTL)
٢. سکڵی خۆمان: manhwa-style  — پرۆمپتی ستایلی کۆری + لیستی ڕەنگ و ڕووناکی
٣. سکڵی خۆمان: character-lock — کارەکتەر بە یەک شێوە لە هەموو پانێلەکان
٤. ڕیدەری وێب توون بە RTL و فۆنتی کوردی (Rabar / Unikurd)
٥. دانانی `LICENSE` و مەرجی بەکارهێنان بۆ مانهواکە
```

**لۆژیکی دروستی وێنە (بۆ ئەوەی وێنە ڕاستەقینە بێت):**
- هەر جارێک وێنە دروست دەکرێت، **هەمان ناو و هەمان وەسف**ی کارەکتەر بەکاربهێنە (character sheet).
- ستایلی ستوونی ٢:٣ (وێب توون) نەک ئاسایی.
- پرۆمپت دەبێت ئەم پێکهاتانە هەڵبگرێت: `cel shading`, `thin black ink lineart`, `glossy specular highlights`, `layered iris with dot highlights`, `cinematic rim light`, `Korean webtoon style`.
- ئەم قەدەغانە: `no text, no watermark, no western cartoon, no chibi, no 3D render`.
