# Imgur signed-in upload, fetch and delete on k72 (#2417)

Live proof of the Imgur destination's **Signed in** mode against imgur.com, 2026-12-08 13:28–13:39 UTC.

- Host: k72, Kubuntu 26.04 Plasma Wayland (physical desktop, wall VNC), desktop lock `imgur-signin-1`, released clean.
- Browser: Firefox Snap 161 (`/snap/bin/firefox`, found through Ubuntu's `/usr/bin/firefox` wrapper).
- Worker: `putgd-imgur-worker` built from PR #2417 head `c322b531dc555417ebb1363ebb7c07d5310377e5`, sha256 `72cd17194af4469f108c150a927d4a025c692c893cd67e87bed3360b7c685cd4`.
- Destination profile `imgur-lab-signed`, settings `account: signedIn`, `browser: firefox`. The profile lives at
  `~/snap/firefox/common/putgd/imgur/imgur-lab-signed` (mode 0700).
- Delete keys read `[redacted]` in every file here; the lab account's credentials were read only inside the
  typing process and never printed.

## Results

| Step | Result |
| --- | --- |
| `signIn`: put.gd's visible window at imgur.com/signin ([picture](01-signin-window.png)) | Lab account typed over VNC and submitted as a person would. No visible challenge (only the reCAPTCHA badge). Worker answered `{"ok":true,"result":{"signedIn":true}}` and closed its window itself ([answer](signin-answer.jsonl)) |
| `testUpload` signed in | Uploaded `rLjvSAZ.png`, read back 200 PNG 32×32, image and album deleted, link then `missing` ([trace](run1-signed-run.jsonl), first line) |
| Real signed-in `upload` | `EJlRhLm.png`, album `YYukWXB` ([trace](run2-signed-run.jsonl)) |
| Fetch back | `https://i.imgur.com/EJlRhLm.png` 200 `image/png` (Imgur re-encodes, so bytes differ) |
| `remove` | Checkpoints `delete_intent` → `done`, `albumDeleted: true`, `ok: true` |
| Gone | `EJlRhLm.png` 302 → `removed.png`; album `YYukWXB` 404 from `api.imgur.com/3/album` |

## A leftover from the harness, and its cleanup

The first upload run's harness didn't answer the worker's durable checkpoint, so `remove` stopped before
deleting anything with `imgur_checkpoint_timeout` (correct worker behaviour: no deletion without a saved
intent). That run's image `eG1wO8r` and album `jFxJ23j` were then deleted by hand in the signed-in account's
own pages ([post](04-leftover-post-signed-in.png), [Delete post](05-leftover-delete-post.png),
[Delete image](06-leftover-delete-image.png)). Final checks at 13:38 UTC:

- `i.imgur.com/eG1wO8r.png`, `EJlRhLm.png`, `rLjvSAZ.png`: all 302 → `https://i.imgur.com/removed.png`.
- Albums `jFxJ23j` and `YYukWXB`: 404 from the API.

Nothing from these runs remains on Imgur. The forced-challenge handoff, sign-in window close and sign-out
proofs are in [2026-12-08-imgur-handoff-and-sign-in](../2026-12-08-imgur-handoff-and-sign-in/README.md).
