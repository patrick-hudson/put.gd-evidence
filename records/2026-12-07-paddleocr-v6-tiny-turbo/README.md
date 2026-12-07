# PP-OCRv6 Tiny + Turbo `PaddleEngine` Evidence (2026-12-07)

## Physical Desktop Screenshots (Debian 13 KDE Plasma Wayland, `d69`)

Captured from an isolated session (`XDG_CONFIG_HOME` / `XDG_DATA_HOME` / `XDG_STATE_HOME` / `XDG_CACHE_HOME` under `/tmp/pv6`) running the built `putgd` + `putgd-ui` + `putgd-cli` + `putgd-ocr` against Debian 13 `libonnxruntime1.21` (`1.21.0`):

- `settings-text-paddle-download-dark.png`: Dark theme, `Settings -> Text & redaction`, `PaddleOCR (higher accuracy)`, `Not downloaded (PP-OCRv6 Tiny, 6.02 MB)`
- `settings-text-paddle-download-light.png`: Light theme, `Settings -> Text & redaction`, `PaddleOCR (higher accuracy)`, `Not downloaded (PP-OCRv6 Tiny, 6.02 MB)`
- `settings-text-paddle-ready-light.png`: Light theme, `Ready (PP-OCRv6 Tiny, 6.02 MB)` after live IPC `text.downloadModel` (6,310,176 B verified against pinned SHA-256s)
- `settings-text-paddle-ready-dark.png`: Dark theme, `Ready (PP-OCRv6 Tiny, 6.02 MB)`

## Release `-O3` Benchmark (Aurora Fedora 45, `aurora-amd`, `onnxruntime 1.26.0`, Quiet Lease)

- **Corpus:** 150-scene `redact_fuzz` (`seed=paddle2026`), serial (`--jobs 1`), real confined `putgd-ocr --engine paddle`
- **Errors:** `0 / 150`
- **End-to-end `totalMs`:** p50 `156.0 ms`, p95 `361.0 ms`, p99 `453.0 ms`, mean `187.3 ms`
- **Helper `recognizeMs`:** p50 `92.0 ms`, p95 `293.0 ms`, p99 `382.0 ms`, mean `119.3 ms`
- **Peak RSS (150-scene corpus):** `180.8 MiB` (`185,176 KiB`)
- **Profile `all` full-cover recall (1,412 non-gap secrets):** `97.31%` OCR-attributable (`1,374/1,412`, `FN(ocr)=25`, `PARTIAL(ocr)=13`), `96.95%` overall (`1,369/1,412`)
- **Profile `check` (upload check: card/key/list):** `FN(ocr)=13`, `PARTIAL(ocr)=0`, `FP(ocr)=16`
- **24 MP (`6000x4000`) Release `-O3` checks:**
  - Normal text density (18 lines, 843 chars, banded): `totalMs = 740 ms`, `recognizeMs = 398 ms`, Peak RSS `213.4 MiB` (`218,552 KiB`)
  - High text density (126 lines, 9,910 chars, banded): `totalMs = 1,335 ms`, `recognizeMs = 993 ms`, Peak RSS `257.1 MiB` (`263,244 KiB`)

## Cross-Distro Live End-to-End Verification

- **Debian 13 (`d69`, ORT `1.21.0`):** In-place upgrade from pre-seeded retired `ppocrv5-mobile-en` directory via `putgd-cli --download-ocr-model` succeeded cleanly (removed stale `ppocrv5_en_dict.txt`, verified all 4 `ppocrv6-tiny` SHA-256s). Multilingual confined `putgd-ocr --engine paddle` verified across `eng`, `chi_sim`, `deu`, `fra`, `spa`, `pol`, `tur` (`74-77 MiB` Peak RSS) and clean `language_unavailable` rejection for uncovered `rus`. Zero ORT 1.21 `Schema error` stderr spam.
- **Aurora Fedora 45 (`aurora-amd`, ORT `1.26.0`):** Fresh `putgd-cli --download-ocr-model` verified all 4 `ppocrv6-tiny` SHA-256s (`6,310,176 B`). Multilingual confined `putgd-ocr --engine paddle` verified across `eng`, `chi_sim`, `deu`, `fra`, `spa`, `pol`, `tur` (`89-98 ms` total, `74-78 MiB` Peak RSS) and clean `language_unavailable` rejection for `rus`.
