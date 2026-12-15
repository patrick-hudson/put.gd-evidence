# PaddleOCR on first use

The two screenshots show Settings → Text & redaction on the same physical Debian 13 Plasma 6.3.6 Wayland desktop. The baseline uses Silver explicitly to keep the layout consistent. The updated profile leaves both layout and recognition engine unset.

| Build | Revision | Debian package SHA-256 |
| --- | --- | --- |
| Before · 26.1215.8676-nightly | `5f3e7e12b11ead8c07e935feaeb06d2f5dbc48a7` | `e36c6301a0abbea8749855367c8f0d7b52cfd64a4f68d29b6c313c33f16ecde8` |
| After · 26.1215.8685-dev | `5b93928d3d234b3023e7744903dc5d019722ec4d` | `24d067e37d1c36d1f56fa3a71d11fee8bcee4768dfebf0dc30782804087ba8a2` |

## Source and first-use checks

The code head is `ab85a6057b03ac9b06737126527e66abd8f25b7e`. Its tree matches CI merge `5b93928d3d234b3023e7744903dc5d019722ec4d` on nightly `641567d255276b4f7b7d64c9bdbbbd0b7a7edeb0`. Only the integration test's data directory isolation changed after `3cd807e5f`.

- Fedora 44 passed six first-request integration cases on the final test revision. Each of the three engine choices ran against both successful and unsuccessful delayed probes.
- On the production code at `3cd807e5f`, eleven network-isolated startup scenarios exercised loadable and present-but-unloadable ONNX Runtime. The implicit choice could fall back to Tesseract. Explicit PaddleOCR remained pinned. An incomplete sensitive-text check paused the operation.
- With an absolute custom library location outside the helper's allowed paths, the confined probe and recognition both rejected the runtime. Both worked when it was available under the allowed prefix.
- The quality harness ran each engine and rejected a mismatched engine receipt. Tesseract missing and corrupt language data both produced `language_unavailable`.
- A checkout with `core.autocrlf=true` preserved the pinned pack and license bytes. The model files total 6,310,176 bytes. The pack and the separate user download have independent lifetimes.
- On Debian, a fresh trace of operation `d93b15aa-3d62-4afe-904b-36eff3f27968` showed the packaged resident launching `putgd-ocr --engine paddle` without a model directory. The helper loaded the distro runtime and returned the expected result. No Tesseract trained data was opened. The independent GStreamer plugin scanner also opened the runtime while probing recording plugins.

## What the desktop tests covered

The physical Debian 13 test used the extracted CI DEB and a private configuration. KWin initially returned `capture_permission` without an installed desktop entry. For the rerun the package's desktop entry was temporarily registered for the extracted executable, then removed. The desktop lease cleanup check passed.

| Wayland operation | Operation ID | Result |
| --- | --- | --- |
| Editor and Quick redact | `dac7b99a-f63d-4634-9647-16878e5928e2` | Recognized the synthetic image and created one matching redaction |
| Clipboard image | `b7b19aa0-4770-4013-95ff-cfa4f663b96b` | Matched the expected text |
| Window | `fba9db78-e2bd-415a-9d27-8fd29f0c824c` | Matched |
| Monitor | `ebff743f-8896-4c74-9b01-3e033ea2aa15` | Matched |
| Desktop | `a72b282d-5295-4770-8a97-58e305b2d387` | Matched |
| Region | `893c5061-3329-476e-bb4f-64a53bf2d42b` | Matched |
| Copy text action | `411c952c-e781-4044-87ff-3349aa977043` | Completed and copied |
| History copy | `c8f85b18-f12e-4951-add2-e816d5ee72fc` | Matched and copied |
| History source | `93c22614-f3b4-4765-9b19-a1f88c13aae9` | Matched |

## Debian offline profiles

All eleven scenarios ran in separate network namespaces with isolated configuration and data. The GUI tests above supplied clipboard evidence because the headless History case could read text but had no clipboard.

- A new profile and a profile with no engine key both used PaddleOCR. The latter preserved English and German and used both. Stable `v26.1201.7501` had no saved engine preference. This exercised the configuration transition using a fixture.
- Explicit PaddleOCR and Tesseract each ran successfully. With ONNX Runtime hidden, the implicit preference reported PaddleOCR as preferred and used Tesseract. Explicit PaddleOCR returned `engine_unavailable`.
- Removing a verified user pack and removing a deliberately damaged copy both left the embedded pack usable. Recognition succeeded without a user ONNX file.
- The editor, Quick redact and History recognized the synthetic image. A sensitive-text match paused operation `9f8750f7-ca47-4998-bbb8-51b67dd3aa61`. An unsupported language paused `4bb50a95-7c20-49fa-9a57-82e1b4428c0f` with an incomplete check and `language_missing`. Both were cancelled before transfer.

## Package verification

[CI run 49620836401](https://github.com/patrick-hudson/put.gd-desktop/actions/runs/49620836401) produced these development packages. Each artifact archive matched its GitHub SHA-256 digest. The following hashes identify the inner package files.

| Target | SHA-256 |
| --- | --- |
| Arch | `00c2791f3bfba7969f68552e949a55dc48acb1d9356622aa973a734fc27a5455` |
| Debian 13 | `24d067e37d1c36d1f56fa3a71d11fee8bcee4768dfebf0dc30782804087ba8a2` |
| Ubuntu 24.04 | `64d4fc51371bc7672cde0c677fdfb76af0ff09a59be1722995ce2fc0ae2d6c8d` |
| Ubuntu 26.04 | `ebfdbf89363fa1545242bbafc254c16aee52c91465fa76682e0b86107ca89785` |
| Fedora 44 | `698b2d525d0719ee280377829a3fb0732f74f2dbf5b5603e14ad1e25b748daee` |
| Fedora 45 | `10d2cda848fdda9df011ddd51100999b5865e251ffca6a0f53dfc2a01f2cf6d6` |
| AppImage | `ad66364383e7068c56477f02bf7065a5ce31931db89d71ab98e30c1bbdef7e88` |

The native packages were installed with apt `--no-install-recommends`, dnf `install_weak_deps=False` or pacman `-U`. After installation, only loopback remained in each container. Each new profile reported both preferred and active engine as PaddleOCR, a verified embedded pack and a missing user copy. Each operation recognized the expected synthetic text and left the user model absent.

| Target | ONNX Runtime | Library | Offline recognition operation |
| --- | --- | --- | --- |
| Arch | 1.29.0 | `/usr/lib/libonnxruntime.so.1` | `fb918fe5-07c4-456f-9d9c-ad34f06d943a` |
| Debian 13 | 1.21.0 | `/usr/lib/x86_64-linux-gnu/libonnxruntime.so.1.21` | `ee8f73c3-2307-48df-b2fd-b5a51bf19061` |
| Ubuntu 24.04 | 1.32.0 | `/usr/lib/x86_64-linux-gnu/putgd/libonnxruntime.so.1` | `d8113fcf-712e-4471-97fb-8c10850f8c2c` |
| Ubuntu 26.04 | 1.23.2 | `/usr/lib/x86_64-linux-gnu/libonnxruntime.so.1.23` | `62c7a9c8-1aed-4bd9-8dcb-d1a543c71131` |
| Fedora 44 | 1.22.2 | `/usr/lib64/libonnxruntime.so.1` | `d8d5acc9-6bd3-42b2-a492-a53bd1a14ec1` |
| Fedora 45 | 1.26.0 | `/usr/lib64/libonnxruntime.so.1` | `b4094bc1-4cfa-4146-ab08-93d923b7c9cc` |
| AppImage | 1.32.0 | `usr/lib/libonnxruntime.so.1` inside the AppImage | `8c7dc99a-ddf7-4116-96e3-b5756ea79061` |

The extracted AppRun and the normal FUSE launcher both worked offline. The first launcher attempt used a remapped user namespace, where the runtime printed a fusermount warning before CLI JSON. Repeating as the regular lab user in a network-only namespace completed operation `5487fb92-75ca-4232-ad0b-9fc8b471577e` with the bundled engine. The bundled Apache-2.0 license matched the DEB and the AppImage notices identified both source revisions. The Fedora 44 RPM's resident, CLI, helper and English catalog matched the installed files by SHA-256. The real MCP stdio session verified the bundled engine and recognized an image offline in operation `b62f5cc7-a5ea-41f9-b2f7-f893db7bcfde`.

A second clean Debian run under strace followed all child processes through startup, file recognition and exit. There were zero IPv4 or IPv6 destinations in connect, sendto, sendmsg and sendmmsg calls. The harness disabled version counting and used an isolated network namespace. No download was requested.

## Arch provider checks

Both the prebuilt and AUR recipes require the shared `onnxruntime` dependency. Pacman selected `onnxruntime-cpu` 1.29.0-4 for a clean installation. Separate solver runs used isolated pacman databases populated with the stable 26.1201.7501 package and the records from each provider package. The upgrade plans included the new put.gd and no runtime replacement. No GPU stack was installed.

The clean installation ran the production helper with the CPU runtime. Four more network-disabled containers each mounted one provider's actual core library over the corresponding CPU library in a snapshot of that install. Every probe loaded `/usr/lib/libonnxruntime.so.1` at 1.29.0 via the helper's C API v21. Each recognition used CPU inference and matched the synthetic input.

| Provider | Upgrade plan | Offline recognition operation |
| --- | --- | --- |
| CPU | Retained | `fb918fe5-07c4-456f-9d9c-ad34f06d943a` |
| CUDA | Retained | `067c540f-26d0-4eeb-80a8-0467a5fa7c7e` |
| ROCm | Retained | `991e7043-ae0d-4fd0-8ad9-2365a0764da4` |
| Optimized CUDA | Retained | `34fa623d-e6d2-4fbe-863a-f26b3bc4118c` |
| Optimized ROCm | Retained | `fe61b895-df8c-4484-86e4-0efa4f3bbd14` |

## Scope

These were package and OCR checks for #2601. Native installs used clean distro containers on Fedora 44. Physical desktop evidence covers Debian 13 Plasma Wayland. Ubuntu 24.04 supplies the Mint 22 package, Ubuntu 26.04 supplies the Kubuntu package, and the immutable installer uses AppImage. The shared packages were exercised here without a separate Mint, Kubuntu or immutable OS installation. Full release acceptance and GPU execution are outside this evidence.
