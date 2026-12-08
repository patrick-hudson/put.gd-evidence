# PaddleOCR missing-model warning and download on switch

Pictures for the put.gd-desktop pull request from branch `fix/paddle-missing-model-ux`,
rendered from source commit `508bb4120f95207d5a652e0423c863b3c5e71e5e` (Debug dev build on f44,
Fedora 44) by `putgd-ui-catalog` through `tools/ci/check_catalog_render.py`, offscreen, in the
dark and the light scheme. The catalog footer shows its fixed synthetic build label, not the
source commit. Red boxes and labels were added afterwards to call out the change.

- `sensitive-prompt-paddle-model-missing-{dark,light}.png`: catalog state
  `70j-sensitive-prompt-paddle-model-missing`. The check before uploading, with PaddleOCR chosen
  and no model downloaded, now says the model isn't downloaded and how to fix it. Before this
  change the same prompt said "Text recognition is not available."
- `settings-paddle-download-started-{dark,light}.png`: catalog state
  `settings-text-engine-paddle-downloading`. Settings → Text & redaction after choosing PaddleOCR:
  the model download is running with its progress bar and Cancel.

Tests on the same commit (f44): text_service_integration, gui_editor_window,
text_job_integration, paddle_model_contract, gui_settings_capture (and three repeats) and
sensitive_check_integration all passed.
