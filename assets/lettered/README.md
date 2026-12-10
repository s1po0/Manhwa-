# پەڕە لێتەرینگکراوەکان

ئەم وێنانە بە `tools/kbubble.py` دروستکراون — دەقی کوردی بە کۆد، نەک AI.

- `page-dragon.png` — بڵاوەی چوارگۆشە، فۆنتی نەسخ (Noto Naskh Arabic)
- `page-portrait.png` — بڵاوەی ئێلیپس، دووکەڵ بۆ چەپ

## دروستکردنەوە

```bash
.venv/bin/python tools/kbubble.py -i assets/manhua-v3-dragon.png \
  -t "ئەمە دراژی زێڕینە کە هەزار ساڵە خەوتووە" \
  -b 45,70,350,165 --font naske --size 33 --out assets/lettered/page-dragon.png
```
