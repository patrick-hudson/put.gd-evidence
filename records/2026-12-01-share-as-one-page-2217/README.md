# Share as one page (#2179, PR #2217): PR pictures on m74

These are the annotated pictures for PR #2217, "share several History items as one ordered, captioned page
behind one link". They were taken on 2026-12-01 from real desktop windows on m74 (Linux Mint 22.3,
Cinnamon, X11, 1920×1080), each cropped to put.gd's own window or to the throwaway Firefox window.
The call-outs are drawn with put.gd's own image editor (rectangle, arrow, text; colour #D7263D).

## Builds

| Pictures | Build | Source |
| --- | --- | --- |
| "after", `01-after` to `07b` | `26.1201.7775~dev+g1d56918295d0`, the `release-native-ubuntu24.04` package of PR #2217's CI run [46735526741](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/46735526741), installed with apt | PR head `25586d27e58afd8484de4e67f251ece093217dde` (feat/2179-share-page, which includes #2247 and #2245). The package is built from GitHub's merge commit `1d56918295d029dc970297565f45c28d334be216` (parents: nightly `65afedc09` and the head `25586d27e`) |
| "before", `01-before` | `26.1201.7650-nightly` (`ec0d36da6267925189dac6f2748123a01cff9e6f`), the published nightly AppImage, run extracted from a private folder | release `v26.1201.7650-nightly` (SHA256SUMS checked) |

`raw/build-before.json` and `raw/build-after.json` are `putgd-cli --version-json` from each run.

## How

`tools/page2217.py` starts a private resident of the build under test on m74's desktop. It has its own
XDG folders and runtime folder, session credentials only, and nothing of the desktop user's configuration
or keyring. The script drives put.gd through `putgd-cli` and the session socket as an agent would. The
single-item Delete from destination… is a real pointer click on the inspector's button.

- **Destination:** the restricted Backblaze B2 test bucket, under a run-only prefix. Its key was read on
  the builder inside the script only. It was never printed, logged or written, and a scan of each run's
  files for it found none.
- **Data:** all items are synthetic pictures drawn by the script.
- **Encrypted page:** its passphrase ("synthetic river lantern 2217") is a made-up value for this page only.
- **Recipient pages:** opened from their real B2 links in Firefox 158 with throwaway profiles, at desktop
  width in a visible window. The phone-width picture (`06b`) is the same Firefox rendering the link at
  390 px wide, headless, because a visible Firefox window can't be made that narrow.
- **Theme:** the nightly AppImage follows the light desktop, so its run pins put.gd's theme to dark to
  match the "after" pictures. The "after" build shows dark with the system setting.
- **Cleanup:** after each run, every object put in the bucket (items and pages) was deleted through put.gd
  (`delete.prepare`/`delete.confirm`), the destinations were removed, and the private resident quit.

`raw/` holds the captures before annotation, plus `composer-state.json` (`ui.page inspect` at picture 02).
`tools/annotations.json` holds the call-outs, drawn by `tools/annotate-run.sh` in a headless private
resident of the same package.

## Pictures

| File | Shows |
| --- | --- |
| `pictures/01-before-history-selection.png` | Nightly: three items selected in History offer Copy 3 links and Delete from destination…, and no way to share them together. |
| `pictures/01-after-history-selection.png` | The same selection with this PR: **Share as one page** in the selection's actions. |
| `pictures/02-composer.png` | The composer with three ordered, captioned items, the title, **To** (Team bucket) and **Encrypt**. |
| `pictures/03-composer-untested.png` | Choosing a destination that hasn't passed Test upload and link: the reason and Open Destinations; Share is off. |
| `pictures/04-history-page-details.png` | The shared page as one History entry, and its details: items with captions, Copy link and **Edit as new page**. |
| `pictures/05-delete-item-on-live-page.png` | Deleting an item that is on a live page: the confirmation says the page keeps its own copy. |
| `pictures/06-recipient-desktop.png` | The recipient's page in Firefox at desktop width: title, numbered steps, captions and Download. |
| `pictures/06b-recipient-phone.png` | The same page at 390 px: one column, View actual size and Download under each item. |
| `pictures/07-encrypted-passphrase-prompt.png` | An encrypted page with a passphrase: the prompt before anything shows. |
| `pictures/07b-encrypted-opened.png` | The same page after the passphrase, decrypted in the browser. |

Result: every picture shows the expected state on the named build. Nothing of the desktop user, other
windows, keys or credentials is in any picture.
