# Uguu destination: Settings pictures and a live run against a real Uguu server

Evidence for the `uguu` destination (branch `feat/uguu-destination`, commit `9a2cf21e23b5`):
uploads to a self-hosted [nokonoko/Uguu](https://github.com/nokonoko/Uguu) server.

## Settings pictures

Rendered offscreen by `putgd-ui-catalog` (catalog part `main-3`, `PUTGD_CATALOG_THEME` dark and
light) from the `9a2cf21e23b5` tree, built on f44 (Fedora 44) on 2026-12-08. Synthetic catalog data
only. Callouts were drawn afterwards.

| Picture | What it shows |
|---|---|
| `dark-add-destination-menu.png`, `light-add-destination-menu.png` | **Add destination** offers Uguu under **File servers**, between SFTP and WebDAV |
| `dark-uguu-new.png`, `light-uguu-new.png` | A new Uguu destination: the disclosure first (public links, put.gd can't delete), the Server card, and **Test connection**, which uploads nothing |
| `dark-uguu-server-saved.png`, `light-uguu-server-saved.png` | `files.example.com/upload` typed: saved as the base address `https://files.example.com` |
| `dark-uguu-plain-http.png`, `light-uguu-plain-http.png` | `http://192.168.1.20:8080` typed without the switch: it stays typed with the reason, the last good address stays saved, and **Allow plain HTTP** appears |

## Live run against a real Uguu server

- Server: Uguu at upstream commit `93fda88bc6de0b08490911b35262c063b729bb42`, built from its own
  `Dockerfile` with Podman on aurora-amd (`192.168.68.71`). Its `config.json` defaults were kept
  (`FILTER_EXTENSIONS` blocks `.html`, `.svg`, `.exe` and others) with `DOMAIN` and `FILE_DOMAIN`
  set to `192.168.68.71:8443` and `192.168.68.71:8443/files`. nginx served TLS on 8443 with a
  private lab CA (passed to the worker through `PUTGD_CA_BUNDLE`), plain HTTP on 8080, and
  `client_max_body_size 2m` so a small file shows the server's own `413`.
- Client: the production `putgd-uguu-worker` built from `9a2cf21e23b5` on f44 (`192.168.68.70`),
  driven by `live_uguu.py` with the same stdin requests `UguuProvider` sends. Synthetic payloads
  only. Results: `live-uguu-results.jsonl`.

| Case | Result |
|---|---|
| Test connection over TLS | passed: `uguu: true`, `uploaded: false`, HTTP 400 "No input file(s)" |
| Synthetic PNG upload | uploaded; link `https://192.168.68.71:8443/files/<name>.png` fetched with HTTP 200 and a matching SHA-256 |
| `.html` and `.svg` uploads | failed `uguu_type_refused`: "doesn't accept this type of file (HTTP 415): Filetype not allowed." |
| 3 MB upload over the 2 MB limit | failed `uguu_too_large` (HTTP 413), no HTML in the message |
| Plain `http://…:8080` with Allow plain HTTP | uploaded; Uguu's `https` link accepted and fetched with a matching SHA-256 |
| Plain `http://` without the switch | refused before any request: `uguu_settings_invalid` |
| Test connection to a non-Uguu address (`…/files`) | failed `uguu_not_detected` (HTTP 404) |
| Test connection to a closed port | failed `uguu_connect_failed` (connection refused) |

On the server, only the uploaded PNGs were stored: the refused files and the Test connection
requests left nothing. The container and its files were removed after the run.
