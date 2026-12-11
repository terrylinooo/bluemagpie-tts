# Measured accuracy

| Test | Result |
|---|---|
| Built-in voices, better of two recognizers | Error rate 15.5% Chinese, 4.9% English, 10.7% overall (Taiwanese Mandarin, Simplified Chinese and English) |
| Official internal test | 7.4% CER (11.4% baseline) |
| Cloning with public recordings | 0.64 mean speaker similarity and 13.3% error rate, worst on both measures among 11 models. English similarity was 0.48. |

## Mixed Chinese-English lines

Direct clones copy the reference accent. Test line `使用 Claude Code 最好使用 CLI 讓 agent 發揮最強戰力` used an 8-second Chinese male reference.

| Voice | Similarity | English |
|---|---|---|
| Direct clone | 0.72–0.75 | Claude → “calco” / “Talko”, CLI → “AI” / “Ali” |
| Vector from that clip (100%) | about 0.37 | Misread |
| Built-in `hung_yi_lee` | — | Correct |
| 80% user vector + 20% `hung_yi_lee`, cfg 2.5, 25 steps | about 0.5 | Correct in 5 of 5 runs |

The blend was selected from 36 combinations (100% / 80% / 60% user vector × cfg 2.0 / 2.5 / 3.0 × 10 / 25 steps × 2 seeds).

```bash
python3 <skill-dir>/scripts/bluemagpie_tts.py centroid --ref a.wav --ref b.wav --ref c.wav --out me.pt
python3 <skill-dir>/scripts/bluemagpie_tts.py clone --centroid me.pt --mix hung_yi_lee:0.2 --cfg 2.5 --steps 25 --n 3 --text "<line>"
```

## Precision

`--fp32` gave the same Whisper results as bfloat16 and took about 30% longer (5.7 → 7.6 s and 8.8 → 11.5 s per line).

## Whisper

`--verify` compares each take with the input. For comparison, it converts Chinese to Simplified and then toneless pinyin. Listen for tone, accent and prosody. If Whisper spells a correctly read “Claude” as “Cloud,” pass `--aliases` with a TSV row `Claude<TAB><TAB>cloud`.
