# Voices and generation

## Built-in voices

`say` loads the general female voice `female_voice` or Prof. Hung-yi Lee's `hung_yi_lee` vector from `checkpoints/speaker_centroids.pt`. See [voice permissions](license.md).

## Reference recording

Use `clone --ref` (`reference_wav_path` in the API). Supply a quiet, echo-free WAV of one speaker, at least 3 seconds long, ideally 5–10 seconds. No transcript is needed. Direct cloning uses the first `--ref` if given several. For English pronunciation, see the [mixed-language results](accuracy.md#mixed-chinese-english-lines).

## Speaker vectors

`centroid` computes an ECAPA-TDNN `[192]` vector (`speaker_centroid` in the API). Several clips of the same speaker give a steadier vector. Keep the `.pt` voiceprint private. `.gitignore` excludes `*.pt`.

```bash
python3 scripts/bluemagpie_tts.py centroid --ref a.wav --ref b.wav --ref c.wav --out me.pt
python3 scripts/bluemagpie_tts.py clone --centroid me.pt --text "..."
```

`--mix name:weight` blends normalized vectors and preserves the user's vector norm. Use it with `--centroid` or repeat `--ref` to compute a vector from all clips.

| Flag | Default | Notes |
|---|---|---|
| `--cfg` | 2.0 | `cfg_value`. Recommended 2.0–2.8. Higher follows the conditioning more closely and can sound less natural. |
| `--steps` | 10 | `inference_timesteps`. More steps take longer. |
| `--fp32` | off | Uses float32 in place of bfloat16. See [precision timings](accuracy.md#precision). |
| `--n` | 1 | 1–10 takes per line. For important lines, try `--n 3` or more because seeds vary. |
| `--seed` | random | Sets the first seed, with successive takes counting up. The manifest records each seed. |

## Text and batches

Send Traditional Chinese as written. Split long text into lines of 1–3 sentences (under 15 seconds). End each line with punctuation such as `。！？` to prevent garbling. The skill adds `。` when needed.

Example `--jobs` file. `cfg` and `steps` are optional overrides.

```json
[{"id": "npc-01", "text": "...", "cfg": 2.5, "steps": 25}]
```

## Output

`./bluemagpie-tts-output/<time>-<name>/` contains raw WAV files in `raw/`, a player in `index.html`, and text, voice, blend, cfg, steps, seeds, device and timings in `manifest.json`. With ffmpeg, each take adds `<id>-seed<seed>.wav` and `.mp3` by default at 48 kHz, with silence trimmed, a 30 ms fade-out and -16 LUFS normalization.

## Fine-tuning

BlueMagpie-TTS has no official training code. A LoRA based on VoxCPM's data format produced poor results on 200+ recorded lines.
