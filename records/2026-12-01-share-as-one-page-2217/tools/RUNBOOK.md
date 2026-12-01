# #2217 picture run (m74, Cinnamon X11)

Prepared before the final head; run only once the coordinator names it.

1. `python3 tools/lab/desktop_lock.py acquire m74 --resource quiet --owner W3 --session 4e0448 --purpose "#2217 PR pictures" --minutes 45`
   (its own command; heartbeat/extend while working; show the run on the wall).
2. On m74, into `~/work/p2217/`:
   - "before": `gh release download v<latest nightly> -p '*-x86_64.AppImage'`, `--appimage-extract` into `~/work/p2217/nightly/`
     (run from that folder, never installed).
   - "after": `gh run download <CI run of the final #2217 head> -n release-native-ubuntu24.04`,
     `sudo apt-get install -y ./putgd-*.deb` (only this package, no upgrade of anything else).
     Check `putgd-cli --version-json` names the final head's commit.
3. `python3 page2217.py --build ~/work/p2217/nightly/squashfs-root/usr/bin --run ~/work/p2217/before --phase before`
   `python3 page2217.py --build /usr/bin --run ~/work/p2217/after --phase after`
4. Look at every shot (crop is put.gd's own window or the throwaway browser only; no other window, no key).
5. Write `annotations.json` from the shots (rectangle, arrow, text; #D7263D; width 4; 20–22 px text) and run
   `sh annotate-run.sh /usr/bin <shots> <pictures> annotations.json`.
6. Record `YYYY-MM-DD-share-as-one-page-2217/`: README.md (build identity of both phases, host, what each picture
   shows), `pictures/`, `raw/`, `tools/`; copy to the workstation and
   `python3 tools/maintenance/evidence.py publish <dir>`; report the pinned raw URLs with captions.
7. Release the lock with `--verified-clean`.
