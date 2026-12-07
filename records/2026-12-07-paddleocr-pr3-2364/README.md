# PaddleOCR PR 3 (#2364) — Settings → Text & redaction Light & Dark Desktop Visuals

Captured on physical Debian 13 KDE Plasma Wayland (`d69`, `libonnxruntime1.21` 1.21.0, Qt 6.8.2) against an isolated synthetic configuration with zero private data:

- `settings-text-paddle-download-dark.png` — Dark theme, `Recognition engine: PaddleOCR (higher accuracy)`, `Model: Not downloaded (PP-OCRv5 Mobile English, 12.1 MB)` + `Download model` primary action.
- `settings-text-paddle-download-light.png` — Light theme, same state.
- `settings-text-paddle-ready-dark.png` — Dark theme after live on-demand download & SHA-256 verification (`12,687,733` bytes) via `text.downloadModel` -> `Model: Ready (PP-OCRv5 Mobile English, 12.1 MB)` + `Delete model`.
- `settings-text-paddle-ready-light.png` — Light theme, same state.
