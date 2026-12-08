# Proton helper 51b50c9c P6 facts

CI run 48168289282, pull_request attempt 1, all jobs passed. Package version 26.1208.8371-dev+gb51d948a89c0. Tested merge b51d948a89c04d08b07e3bdf39749defa7541685; parents c4652cbbac382b402d5bd11ae58a810acfcad5d8, 367a73c49a73ba5e32c5c26a7ebff76c5c82b700. These are test-merge CI packages, not a build of the PR head alone. No workflow was dispatched.

Started 2026-12-08 22:00:30 UTC / 16:00:30 US Central (CST). Finished 2026-12-08 23:11:30 UTC / 2026-12-08 17:11:30 US Central (CST).

| Host | Functional | Idle observations (RSS / PSS MiB, one-core CPU %) | Active | Link-password upload / save seconds | First helper wait seconds |
| --- | --- | --- | --- | --- | --- |
| m74 | 27/27 | 1: 10.699 / 7.143, 0.00332% (rejected); 2: 10.699 / 7.143, 0.00332% (accepted); 3: 10.699 / 7.143, 0.00665% (accepted) | 4/4 | 4.77 / 0.26 | 0.029153465759009123 |
| f44 | 23/23 | 1: 19.895 / 14.084, 0.00000% (accepted); 2: 19.895 / 14.084, 0.00665% (accepted) | 4/4 | 3.61 / 0.35 | 0.03386856196448207 |
| k72 | 27/27 | 1: 10.758 / 6.055, 0.00665% (accepted); 2: 10.758 / 6.055, 0.00997% (accepted) | 4/4 | 4.91 / 0.29 | 0.027817359659820795 |

## m74

Run timing: 2026-12-08 22:06:02 UTC / 2026-12-08 16:06:02 CST through 2026-12-08 22:29:45 UTC / 2026-12-08 16:29:45 CST.
Environment: {"clockTicks": 100, "desktop": "cinnamon", "kernel": "6.14.0-37-generic", "logicalCpus": 4, "packageVersions": "cinnamon\t6.6.9+zena\nlibqt6core6\t\nlibqt6core6t64:amd64\t6.4.2+dfsg-21.1build5\nputgd\t26.1208.8371~dev+gb51d948a89c0\n"}.
Run p10m2, active p10m3. UI exit: {"code": 0, "generation": 1, "status": "normal"}. Status: passed.
Active family peak bytes (diagnostic): {"Rss": 297828352, "Pss": 240818176, "Private_Clean": 75919360, "Private_Dirty": 151519232, "Swap": 0}. Active maximum one-minute load: 0.544921875.
Active cases: file-8m 14.62 seconds (completed); region-complete 7.36 seconds (completed); region-cancel 1.61 seconds (cancelled); revoke-all 7.21 seconds (2 revoked).
First helper wait: {"passed": true, "waitedSeconds": 0.029153465759009123, "polls": 1, "keptHelpersReported": true, "first": {"activeHelpers": 0, "keptHelpers": 0, "helperProcesses": []}, "last": {"activeHelpers": 0, "keptHelpers": 0, "helperProcesses": []}, "heldWhileWaiting": {"peakRssBytes": 0, "peakPssBytes": 0, "helperProcesses": 0}}. When run, the wait followed final History revocation and observed no kept helper/held memory; it does not measure post-upload kept memory. f44 final precheck stopped before the wait; its earlier p10f2 wait is retained in the archive.
The additional post-upload 90-second observation was dropped by the coordinator scope cut before it ran on any host.
Cancellation diagnostics: [{"name": "region-cancel", "keptHelpers": 1, "activeHelpers": 0, "helperProcessCountAfter": 1, "helperPidsAfter": [4046124], "helperPidsBefore": [4046124], "newHelpersObservedForCancel": [], "newHelpersForCancelGone": true}, {"name": "cancel-countdown", "keptHelpers": 1, "activeHelpers": 0, "helperProcessCountAfter": 1, "helperPidsAfter": [4046124], "helperPidsBefore": [4046124], "newHelpersObservedForCancel": [], "newHelpersForCancelGone": true}]. A newly started Proton helper was not observed for cancellation when that list is empty; the already present warmed helper was returned to kept state.
Retained numeric archive: {"host": "m74", "archive": "/home/patrick/archives/proton-p6-51b50c9c/m74-numeric.tar.gz", "sha256": "a174fbdb682829d341bebf20949ee19a70536c14ba0a97ddc68a1f8cdf7b2579", "bytes": 336412, "memberFileCount": 44, "verifiedReadback": true, "excluded": "Private profiles, credentials, login, capability URLs, payloads and raw captures."}.
All files kept under /home/patrick/archives/proton-p6-51b50c9c/ are listed with SHA-256 in m74-retained-files.txt (SHA-256 7f07b131fc6fec7634b102d68232d7f877a7a8d436fca1562f24aed3e5687baf).
Restored package: {"host": "m74", "package": "putgd\t26.1208.8361~nightly", "onlyPackageChanged": "putgd"}. Desktop, Proton and quiet locks released with verified-clean receipts; no putgd process or helper remained. Private profiles and scratch removed by exact absolute path using find deletion. Synthetic uploaded files remain in the isolated lab destination by design; every link was revoked. The random synthetic password keychain entry remains lab state as in #2380.

## f44

Run timing: 2026-12-08 22:52:42 UTC / 2026-12-08 16:52:42 CST through 2026-12-08 23:10:42 UTC / 2026-12-08 17:10:42 CST.
Environment: {"clockTicks": 100, "desktop": "gnome-shell", "kernel": "7.2.11-200.fc44.x86_64", "logicalCpus": 4, "packageVersions": "putgd-26.1208.8371~dev+gb51d948a89c0-1.fc44.x86_64\ngnome-shell-50.6-1.fc44.x86_64\nqt6-qtbase-6.11.2-3.fc44.x86_64\n"}.
Run p10f8, active p10f9. UI exit: {"code": 0, "generation": 1, "status": "normal"}. Status: passed.
Active family peak bytes (diagnostic): {"Rss": 345743360, "Pss": 260432896, "Private_Clean": 76578816, "Private_Dirty": 153759744, "Swap": 0}. Active maximum one-minute load: 1.13916015625.
Active cases: file-8m 14.63 seconds (completed); region-complete 7.06 seconds (completed); region-cancel 1.7 seconds (cancelled); revoke-all 6.13 seconds (2 revoked).
First helper wait: {"passed": true, "waitedSeconds": 0.03386856196448207, "polls": 1, "keptHelpersReported": true, "first": {"activeHelpers": 0, "keptHelpers": 0, "helperProcesses": []}, "last": {"activeHelpers": 0, "keptHelpers": 0, "helperProcesses": []}, "heldWhileWaiting": {"peakRssBytes": 0, "peakPssBytes": 0, "helperProcesses": 0}}. When run, the wait followed final History revocation and observed no kept helper/held memory; it does not measure post-upload kept memory. f44 final precheck stopped before the wait; its earlier p10f2 wait is retained in the archive.
The additional post-upload 90-second observation was dropped by the coordinator scope cut before it ran on any host.
Cancellation diagnostics: [{"name": "region-cancel", "keptHelpers": 1, "activeHelpers": 0, "helperProcessCountAfter": 1, "helperPidsAfter": [2250951], "helperPidsBefore": [2250951], "newHelpersObservedForCancel": [], "newHelpersForCancelGone": true}, {"name": "cancel-countdown", "keptHelpers": 1, "activeHelpers": 0, "helperProcessCountAfter": 1, "helperPidsAfter": [2250951], "helperPidsBefore": [2250951], "newHelpersObservedForCancel": [], "newHelpersForCancelGone": true}]. A newly started Proton helper was not observed for cancellation when that list is empty; the already present warmed helper was returned to kept state.
Retained numeric archive: {"host": "f44", "archive": "/home/patrick/archives/proton-p6-51b50c9c/f44-numeric.tar.gz", "sha256": "aae08d2add3da8833b329b7d575161499ccfe76cffeb299be1e24b7a6d869e68", "bytes": 544108, "memberFileCount": 64, "verifiedReadback": true, "excluded": "Private profiles, credentials, login, capability URLs, payloads and raw captures."}.
All files kept under /home/patrick/archives/proton-p6-51b50c9c/ are listed with SHA-256 in f44-retained-files.txt (SHA-256 b3e0f3a3d0b69c8b6f750632df74f152cc884d79615c93d24f31ab0c9cba92cd).
Restored package: {
  "host": "f44",
  "package": "putgd-26.1208.8361~nightly-1.fc44.x86_64",
  "onlyPackageChanged": "putgd",
  "correction": "First restore used stale dnf metadata; refreshed scoped transaction installed newest host repository package before release."
}. Desktop, Proton and quiet locks released with verified-clean receipts; no putgd process or helper remained. Private profiles and scratch removed by exact absolute path using find deletion. Synthetic uploaded files remain in the isolated lab destination by design; every link was revoked. The random synthetic password keychain entry remains lab state as in #2380.

## k72

Run timing: 2026-12-08 22:21:40 UTC / 2026-12-08 16:21:40 CST through 2026-12-08 22:40:34 UTC / 2026-12-08 16:40:34 CST.
Environment: {"clockTicks": 100, "desktop": "plasmashell", "kernel": "7.0.0-38-generic", "logicalCpus": 4, "packageVersions": "cinnamon\t\nkwin-wayland\t4:6.6.6-0ubuntu0.1\nlibqt6core6\t\nlibqt6core6t64:amd64\t6.10.2+dfsg-7\nplasma-workspace\t4:6.6.6-0ubuntu0.1\nputgd\t26.1208.8371~dev+gb51d948a89c0\n"}.
Run p10k4, active p10k5. UI exit: {"code": 0, "generation": 1, "status": "normal"}. Status: passed.
Active family peak bytes (diagnostic): {"Rss": 375697408, "Pss": 264302592, "Private_Clean": 69509120, "Private_Dirty": 166346752, "Swap": 0}. Active maximum one-minute load: 1.02685546875.
Active cases: file-8m 8.97 seconds (completed); region-complete 6.83 seconds (completed); region-cancel 1.65 seconds (cancelled); revoke-all 6.3 seconds (2 revoked).
First helper wait: {"passed": true, "waitedSeconds": 0.027817359659820795, "polls": 1, "keptHelpersReported": true, "first": {"activeHelpers": 0, "keptHelpers": 0, "helperProcesses": []}, "last": {"activeHelpers": 0, "keptHelpers": 0, "helperProcesses": []}, "heldWhileWaiting": {"peakRssBytes": 0, "peakPssBytes": 0, "helperProcesses": 0}}. When run, the wait followed final History revocation and observed no kept helper/held memory; it does not measure post-upload kept memory. f44 final precheck stopped before the wait; its earlier p10f2 wait is retained in the archive.
The additional post-upload 90-second observation was dropped by the coordinator scope cut before it ran on any host.
Cancellation diagnostics: [{"name": "region-cancel", "keptHelpers": 1, "activeHelpers": 0, "helperProcessCountAfter": 1, "helperPidsAfter": [3709878], "helperPidsBefore": [3709878], "newHelpersObservedForCancel": [], "newHelpersForCancelGone": true}, {"name": "cancel-countdown", "keptHelpers": 1, "activeHelpers": 0, "helperProcessCountAfter": 1, "helperPidsAfter": [3709878], "helperPidsBefore": [3709878], "newHelpersObservedForCancel": [], "newHelpersForCancelGone": true}]. A newly started Proton helper was not observed for cancellation when that list is empty; the already present warmed helper was returned to kept state.
Retained numeric archive: {"host": "k72", "archive": "/home/patrick/archives/proton-p6-51b50c9c/k72-numeric.tar.gz", "sha256": "dfa97dda4c55cc304a83684abd418aeee656b4d241643e00970116fd26d9863a", "bytes": 402435, "memberFileCount": 49, "verifiedReadback": true, "excluded": "Private profiles, credentials, login, capability URLs, payloads and raw captures."}.
All files kept under /home/patrick/archives/proton-p6-51b50c9c/ are listed with SHA-256 in k72-retained-files.txt (SHA-256 9e2151c2fef56a22597f109d87a19c9bcbeeca4312c61e385b70d05e41e5ed6f).
Restored package: {"host": "k72", "package": "putgd\t26.1208.8361~nightly", "onlyPackageChanged": "putgd"}. Desktop, Proton and quiet locks released with verified-clean receipts; no putgd process or helper remained. Private profiles and scratch removed by exact absolute path using find deletion. Synthetic uploaded files remain in the isolated lab destination by design; every link was revoked. The random synthetic password keychain entry remains lab state as in #2380.

Desktop and Qt versions: m74 Mint 22.3, Cinnamon 6.6.9/X11, Qt 6.4.2; f44 Fedora 44, GNOME 50.6/Wayland, Qt 6.11.2 (put.gd extension 28 and AppIndicator ACTIVE); k72 Kubuntu 26.04, Plasma 6.6.6/Wayland, Qt 6.10.2. Exact package-version output is retained in each environment entry.

## Helper rules

After a completed upload (file, batch, text, capture and password-link), within 15 seconds activeHelpers must be 0 and the number of putgd-proton-runtime processes must equal keptHelpers, at most one for this single-account profile. Record the counts; a kept helper is allowed.
After cancellation during a capture/countdown following an upload, apply the same 15-second active=0, process count=keptHelpers<=1 check: the cancel hands the re-warmed earlier helper back to be kept. Record before/after PIDs and newly observed helper PIDs; do not require that earlier kept helper to exit within 40 seconds.
History share/inspect/revoke and account/folder setup retain their 15-second no-helper check; final revoke-all also checks no helper within 15 seconds. After normal UI exit, run wait_proton_helpers.py as a separate step, then count the full 180-second settle from its pass before the unchanged idle windows.
The final repeated f44/k72 runs record a pre-quiet check requiring one-minute load<1, no compiler/ninja/cmake/ctest, and no other putgd process. m74 was already measuring when the coordinator added that check. Quiet leases cover only wait, settle, idle and active measurements; heartbeats were also sent from the workstation.
Every live link encountered during revoke-all was checked for HTTP 200, stricter than #2380’s first-link-only check. No share URL was retained.

## Findings

- First attempts p10m1/p10f1/p10k1 falsely failed region-cancel and cancel-countdown after correct cancellation. Cause: Inherited helpers_gone(40) rejected the earlier upload helper kept for 90 seconds; cancellation correctly hands the warmed helper back to be kept. Resolution: All links revoked; stopped before measurement; retained attempts; full reruns p10*2/p10*3 with active=0, process count=kept<=1 after cancellation.
- k72 p10k2 could not begin idle observation: host load stayed above 1. Cause: Another campaign build began before the quiet lease and overlapped it; build owner ended it and moved work. No process was signaled by this test worker. Resolution: All locks released and package restored while waiting; preserved p10k2; pre-check passed and full run repeated as p10k4/p10k5.
- f44 p10f2 one-process idle assertion failed in 11/1404 samples. Cause: External temporary pg-w test fixtures named putgd/putgd-proton and bash overlapped the measurement. Resolution: Preserved samples; quiet lease released; external work ended and campaign leads asked to avoid these hosts; functional run repeated from the start as p10f4; its final pre-quiet check was blocked again, so p10f5 active was not run.
- m74 idle window1 failed quiet gate (peak load1.574, 68 high-load samples); resource gates passed. Cause: Transient host load; no VM or build process seen, exact source unidentified. Resolution: Window retained and rejected; unchanged driver permits up to4 windows and requires2 clean windows.
- A final f44 full run p10f6/p10f7 was explicitly authorized after the earlier scope cut. Cause: The accepted P6 contract requires two post-use idle windows on each of three desktops; Sr Manager reserved f44 alone for30minutes. Resolution: p10f6 functional passed but immediate prequiet assertion stopped it; after another explicit ruling, p10f8/p10f9 is the final attempt of record.
- p10f6 passed23/23 functional but immediate pre-quiet load assertion stopped before idle. Cause: Load1.8457 immediately after functional use, with no builder or foreign putgd; the harness asserted instead of waiting for decay. Load was0.32 less than2minutes later. Coordinator classified this as harness/instruction fault. Resolution: Resident had already exited normally; p10f6 preserved. Shared pre-quiet step now logs checks every30seconds for up to6minutes and preserves resident on idle failure; Sr Manager explicitly authorized final p10f8/p10f9.
- Last-attempt preflight launcher was invoked after failed staging. Cause: Prestart load1.600 failed; staging had withheld RPM, but launcher was invoked before that result was inspected. Resolution: Installer refused missing RPM before any package action or app start. Locks released; prestart rechecked and passed0.180 at22:52:25 UTC/16:52:25 CST; actual final run began22:52:29 UTC/16:52:29 CST.
- f44 final repeat p10f4 passed23/23 but could not take a quiet lease. Cause: Pre-quiet check observed one-minute load6.619 with cmake2196618 and four cc1plus processes; external build contention. Resolution: Driver had already normally stopped its resident; scope cut permitted no further functional run. Idle not obtained, active not run.
- m74 orchestration footer did not release quiet automatically. Cause: Release CLI invocation omitted required host argument. Resolution: Workstation performed verified-clean quiet releases after observing completed measurements. k72 footer then failed because running its remote SSH-oriented lock CLI on the builder cannot access workstation-only pins; no key/pin copied, and local release passed.
- f44 package cleanup needed refreshed per-user DNF metadata. Cause: Initial scoped downgrade used stale root metadata (8157), then installed8361 after refresh; user-cache metadata still listed8148 so desktop release refused. Resolution: Refreshed per-user repoquery metadata, confirmed installed8361 is newest, and released desktop cleanly. Original archive kept; restored-final.json records correction.

The f44 repeat was started after the Sr Manager confirmed other tests had ended. The k72 build owner stopped their own build; this worker never signaled another campaign’s process. The coordinator later explicitly authorized final full f44 runs p10f6 and then p10f8/p10f9 after the immediate precheck assertion was identified as a harness fault, under a 30-minute host hold to retain the original three-desktop P6 contract. Earlier f44 attempts remain retained. No additional k72 run was made.
Quiet lease releases: m74 22:29:14 UTC / 16:29:14 CST; f44 final23:10:27 UTC / 17:10:27 CST (earlier failed-attempt lease released22:20:24 UTC / 16:20:24 CST); k72 22:40:15 UTC / 16:40:15 CST. The remote footer errors did not affect saved measurements; both leases were released from the workstation with verified-clean receipts.
These untagged CI dev builds report update_check_unavailable, handled as such by the inherited driver. No update gate was fabricated.
The installer auditor ran on d69 from git archive of tested head 367a73c49. Because an archive lacks .git, an exact-argument wrapper answered only the auditor’s git -C ARCHIVE rev-parse HEAD query with that verified archive identity. The wrapper and official advisory snapshot are retained. No other git query was replaced.

## Packages

| File | SHA-256 | Catalog SHA-256 |
| --- | --- | --- |
| putgd-26.1208.8371-dev-appimage-x86_64.AppImage | f7ef925dcaa65a6a16c911aa5ef025182cab97a5022b5dc4b4670a5fe6fc7133 | 38341717b3ce03b0d22645821c1ab815753e58e7e1a60c7b82de905cdd5240ce |
| putgd-26.1208.8371-dev-archlinux-x86_64.pkg.tar.zst | e7159cf894db188cc7dd6ec25df0fda05528a29e09a08c8fbe9fc970221068bc | 38341717b3ce03b0d22645821c1ab815753e58e7e1a60c7b82de905cdd5240ce |
| putgd-26.1208.8371-dev-debian13-x86_64.deb | d7bd821f93232b0c53695826cd70fab8c7b24d202c08acdbc1deab401e189073 | 38341717b3ce03b0d22645821c1ab815753e58e7e1a60c7b82de905cdd5240ce |
| putgd-26.1208.8371-dev-fedora44-x86_64.rpm | 2b844a61c5971b19cf5566065ed4ae1e8ea1f4d5688715dedae6e902ac10cd4c | 38341717b3ce03b0d22645821c1ab815753e58e7e1a60c7b82de905cdd5240ce |
| putgd-26.1208.8371-dev-fedora45-x86_64.rpm | 93b74f90d4a3c4eee23d045302cb224e8bb914442f210ddaa5b75953a3bbafec | 38341717b3ce03b0d22645821c1ab815753e58e7e1a60c7b82de905cdd5240ce |
| putgd-26.1208.8371-dev-ubuntu24.04-x86_64.deb | 698a3535b13d5df28ba525cc8d2ef9194f682ff7235125fb9288dd20405dd6ea | 38341717b3ce03b0d22645821c1ab815753e58e7e1a60c7b82de905cdd5240ce |
| putgd-26.1208.8371-dev-ubuntu26.04-x86_64.deb | 9f25b4d8d5bb6e9c795df0742c9d55902824d4d632d58b5bc4b5b1881855ad4a | 38341717b3ce03b0d22645821c1ab815753e58e7e1a60c7b82de905cdd5240ce |

All seven installer audits passed, each helper SHA-256 51b50c9c8f4a6edc6952ba697ba44a449024a7ff3b09d0386d6b2b67b0acf09c, Bun 1.4.5, SDK js@0.25.0. Package file variants were renamed for audit, with bytes unchanged.


History frames were individually visually inspected before retention: no visible share URL, account name or email. Their SHA-256s:

- m74-history.png: a0f22b92f559701040e78e7de8d74b37fc70986f1d1c5d7bb91f3a0a721f3f6d
- f44-history.png: 887defb0043b510d675f2b168e4440a09c91d7681966ad60fd2a6a63514c50ea
- k72-history.png: 1efb03baa995e6074082859395b18a1f257772d90e55b21d9df0b281facf12a5

Links created and confirmed revoked, across all retained attempts and active runs: m74 44/44, f44 92/92, k72 65/65; total 201/201. No created link was left live.

Final f44 readiness wait: 60 seconds across 3 checks, loads 1.7197, 1.0410 and 0.6294; no builders or foreign put.gd process, same resident kept alive. This wait preceded quiet acquisition, the explicit helper wait and the full 180-second settle.

Final validation on d69: test_proton_p6_evidence.py (1 test), test_proton_package_audit.py (13 tests), and new-receipt schema/identity/digest/resource-claim assertions passed. Gitleaks 8.30.1 reported zero findings on the evidence folder and extracted numeric archives. The pattern check reported no share link or account email; its only exclusions are verified installed GNOME extension UUIDs and the source code’s systemd user-unit placeholder.
