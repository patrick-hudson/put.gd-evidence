# Imgur browser worker: live upload, fetch back and delete on imgur.com

put.gd's Imgur destination (feat/imgur-provider, head d17ab2002, stacked on #2413) uploads through the user's own
browser: Chromium over --remote-debugging-pipe, Firefox over WebDriver BiDi. On 2026-12-08 putgd-imgur-worker was
built on the builders and run against the real imgur.com, anonymously, with synthetic random-pixel PNGs only.

| Host | Browser | Run | Uploaded | Link fetched back | Image deleted | Album deleted | Link after |
| --- | --- | --- | --- | --- | --- | --- | --- |
| f44 (Fedora 44) | Firefox 158.0.1 | testUpload | TYl2qYR, 7 s total | 200, PNG, 3177 bytes | yes | yes (client ID seen) | 302 → removed.png |
| d69 (Debian 13) | Chromium 156.0.8078.114 | testUpload | c2iXZ5G, 5 s total | 200, PNG, 3177 bytes | yes | yes (client ID seen) | 302 → removed.png |
| d69 | Chromium 156 | upload, then remove with the stored receipt (History's path) | KBkl8Vj | 200, PNG, 7033 bytes | yes | yes, after the fix below | 302 → removed.png |
| f44 | Firefox 158 | testUpload, before the fix | LmYEYMh | 200, PNG | yes | not known (see below) | 302 → removed.png |

`linkSame` is false in both testUpload results because Imgur re-encodes the PNG; the link serves a valid PNG.
No browser process and no `imgur-run-*` folder was left on either host after any run.

**Bug found live and fixed.** Before d17ab2002 the worker read Imgur's client ID only from an Authorization header,
but the page sends it as `client_id` in the call's address. Deletion then fell back to Imgur's delete page, which
removes only the image, and the worker counted the album as deleted. The KBkl8Vj album (KW4LeYS) was deleted by hand
from d69 with its stored key and answered 404 afterwards. The first Firefox run (LmYEYMh) didn't record its album ID,
so its empty album (no image in it) may still exist on Imgur. After the fix, both browsers report `clientIdSeen: true`
and delete the album through Imgur's own API call in the page.

Files: the two testUpload results as the worker returned them, the upload-then-remove transcript with the delete
keys redacted, and the outside link checks.
