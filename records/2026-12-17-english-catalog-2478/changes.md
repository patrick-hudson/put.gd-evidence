# English catalog changes

Compared `c33d3dd0e456c20f0c0f21af0f2f41785935accd` with `6077b96cebb2a24de7605bfd343a0138f8b1e835` using the catalog generator and the identity checker’s placeholder comparison. The table shows the rendered service name when a destination now uses a shared entry.

8,360 existing entries have identical English, including renamed entries. The JSON inventory also lists every ID change and parameter change.

| ID | Before | After |
| --- | --- | --- |
| `cli.main.cannot_read_json_parameters_from` | Cannot read JSON parameters from standard input | Can't read JSON parameters from standard input |
| `cli.main.errors_record_is_put_gds` | errors.record is for put.gd's own windows; read the log with errors.list. | errors.record is for put.gd's own windows. Read the log with errors.list. |
| `cli.main.share_history_ids_in_album` | share: History IDs in album order, each with an optional :CAPTION (split at the first ':'); inspect: one album's History ID | share takes History IDs in album order. Add :CAPTION after each ID if needed (split at the first ':'). inspect takes one album's History ID. |
| `cli.ocr_model_download.atomic_pack_replacement_isnt_supported` | Atomic pack replacement isn't supported on this filesystem; delete the existing model before re-downloading. | Can't replace the model in one step on this filesystem. Delete the existing model before downloading it again. |
| `cli.ocr_model_download.atomic_pack_replacement_isnt_supported_2` | Atomic pack replacement isn't supported on this platform; delete the existing model before re-downloading. | Can't replace the model in one step on this platform. Delete the existing model before downloading it again. |
| `cli.update_check.cannot_read_the_update_feed` | Cannot read the update feed. | Can't read the update feed. |
| `cli.update_check.cannot_start_the_software_updater` | Cannot start the software updater. | Can't start the software updater. |
| `cli.update_install.cannot_prepare_the_download_beside` | Cannot prepare the download beside the AppImage. | Can't prepare the download beside the AppImage. |
| `cli.update_install.cannot_read_the_releases_sha256sums` | Cannot read the release's SHA256SUMS. | Can't read the release's SHA256SUMS. |
| `cli.update_install.cannot_save_the_updates_state` | Cannot save the update's state. | Can't save the update's state. |
| `cli.update_install.cannot_write_the_download` | Cannot write the download. | Can't write the download. |
| `cli.update_install.cannot_write_the_download_beside` | Cannot write the download beside the AppImage. | Can't write the download beside the AppImage. |
| `cli.update_install.download_failed` | Cannot download the new version: %{reason} | Can't download the new version: %{reason} |
| `core.artifact_store.cannot_encode_image` | Cannot encode image | Can't encode image |
| `core.artifact_store.cannot_read_source_file` | Cannot read source file | Can't read source file |
| `core.artifact_store.cannot_read_the_folder_archive` | Cannot read the folder archive | Can't read the folder archive |
| `core.artifact_store.cannot_store_the_video_preview` | Cannot store the video preview | Can't store the video preview |
| `core.credential_store.couldnt_find_the_saved_credentials` | Couldn't find the saved credentials in the system keychain. Unlock it; if they're still missing, enter them again in Destinations, or use credentials for this session. | Couldn't find saved credentials. Unlock the system keychain. If they're still missing, enter them again in Destinations or use credentials for this session. |
| `core.editor_job.the_edited_image_could_not` | The edited image could not be prepared | Couldn't prepare the edited image |
| `core.editor_job.the_editors_report_could_not` | The editor's report could not be read. | Couldn't read the editor's report. |
| `core.editor_job.the_image_could_not_be` | The image could not be opened for editing | Couldn't open the image for editing |
| `core.editor_job.the_image_editor_could_not` | The image editor could not start | Couldn't start the image editor |
| `core.folder_zip.cannot_create_the_archive_folder` | Cannot create the archive for %{folder_name} | Can't create the archive for %{folder_name} |
| `core.folder_zip.cannot_read_name_code` | Cannot read %{name}: %{code} | Can't read %{name}: %{code} |
| `core.folder_zip.cannot_start_compression` | Cannot start compression | Can't start compression |
| `core.folder_zip.cannot_write_the_archive_folder` | Cannot write the archive for %{folder_name} | Can't write the archive for %{folder_name} |
| `core.folder_zip.cannot_zip_folder` | Cannot zip %{folder} | Can't zip %{folder} |
| `core.history_store.the_destinations_saved_link_uses` | The destination's saved link uses plain http, so put.gd forgot this encrypted link's key: on plain http anyone on the network path could replace the page. What was uploaded can't be opened; Delete removes it. | The saved link uses plain HTTP. Anyone on the network could replace the page. put.gd forgot the encryption key, so the upload can't be opened. Select Delete from destination… to remove it. |
| `core.image_job.image_could_not_be_decoded` | Image could not be decoded | Couldn't decode the image |
| `core.paddle_model.paddleocr_text_recognition_is_currently` | PaddleOCR text recognition is currently reading the model pack; try again in a moment. | PaddleOCR is reading the model pack. Try again in a moment. |
| `core.poster_job.the_video_preview_could_not` | The video preview could not be made | Couldn't create the video preview |
| `core.qr_image.link_has_expired_cannot_be` | This link has expired and cannot be refreshed | This link has expired and can't be refreshed |
| `core.recording_model.cannot_command_a_recording_that` | Cannot %{command} a recording that is %{name} | Can't %{command} a recording that is %{name} |
| `core.recording_model.the_recording_helper_cannot_command` | The recording helper cannot %{command} while %{phase} | The recording helper can't %{command} while %{phase} |
| `core.settings.sensitive_text_check_invalid` | The sensitive text check must be an object with enabled (true or false) and kinds, with each of email, phone, ip, card, key, name and list set to off, warn or redact. An older categories list (one to seven of those names) may stay beside it. | The sensitive text check needs enabled (true or false) and kinds (email, phone, ip, card, key, name and list, each off, warn or redact). The older categories list can still contain one to seven names. |
| `core.settings_service.cannot_read_the_configuration_file` | Cannot read the configuration file. | Can't read the configuration file. |
| `core.storage_provider.provider_cannot_create_revoke_share` | This provider cannot create or revoke share links | This provider can't create or revoke share links |
| `core.storage_provider.provider_cannot_refresh_an_expiring` | This provider cannot refresh an expiring link | This provider can't refresh an expiring link |
| `core.text_job.paddleocr_could_not_start` | PaddleOCR could not start. Check that ONNX Runtime is installed (%{hint}), or switch to Tesseract. | PaddleOCR couldn't start. Check that ONNX Runtime is installed (%{hint}), or switch to Tesseract. |
| `core.text_job_protocol.text_recognition_could_not_read` | Text recognition could not read the image or write its result | Text recognition couldn't read the image or write its result |
| `editor.editor_canvas.cycle_marks_help` | [ and ] cycle marks; Escape deselects. Tab leaves the canvas. | [ and ] cycle marks. Escape deselects. Tab leaves the canvas. |
| `editor.editor_canvas.pan_help` | Alt+arrow keys pan the image; Alt+Shift+arrow keys pan farther. | Alt+arrow keys pan the image. Alt+Shift+arrow keys pan farther. |
| `editor.editor_commands.an_existing_shape_cannot_change` | An existing shape cannot change kind | An existing shape can't change kind |
| `editor.editor_commands.font_must_be_a_family` | font must be a family name of at most 100 printable characters; empty means the default | font must be a family name of at most 100 printable characters. Empty means the default |
| `editor.editor_commands.text_uses_an_at_point` | Text uses an at point; its box follows the text | Text uses an at point. Its box follows the text |
| `editor.editor_window.choose_redact_blur_arrow_line` | Choose redact, blur, arrow, line, rectangle, ellipse, pen, highlight or step first; add text with editor.apply | Choose redact, blur, arrow, line, rectangle, ellipse, pen, highlight or step first. Add text with editor.apply |
| `editor.editor_window.click_to_drop_the_next` | Click to drop the next numbered step. Numbers count up; set the next one below. | Click to place the next numbered step. Change the next number below. |
| `editor.editor_window.drag_across_text_to_highlight` | Drag across text to highlight it; the box snaps to the lines. Click a word, double-click a line, Shift-click to add a word. Hold Alt for a free box. | Drag to highlight text along lines. Click a word, double-click a line or Shift-click to add a word. Hold Alt to draw a box freely. |
| `editor.editor_window.propertieswidth_needs_pixels_from_200` | propertiesWidth needs pixels from 200 to 10000; the panel is capped at one third of the window | propertiesWidth needs pixels from 200 to 10000. The panel is capped at one third of the window |
| `editor.editor_window.the_discard_confirmation_is_open` | The discard confirmation is open; answer it first (keepEditing or confirmDiscard) | The discard confirmation is open. Answer it first (keepEditing or confirmDiscard) |
| `editor.editor_window.the_edited_image_could_not` | the edited image could not be encoded | the edited image couldn't be encoded |
| `editor.image_editor.that_recognition_result_is_no` | That recognition result is no longer current; inspect the editor again | That recognition result is no longer current. Inspect the editor again |
| `editor.image_editor.the_desktop_did_not_bring` | The desktop did not bring the editor forward; it may show a "ready" notice or highlight its taskbar entry. Click that to show the editor. | The editor opened in the background. Select its taskbar entry or the desktop's “ready” notice to show it. |
| `editor.image_editor.the_edited_image_could_not` | the edited image could not be encoded as PNG | the edited image couldn't be encoded as PNG |
| `editor.image_editor.the_file_exists_pass_overwrite` | The file exists; pass overwrite to replace it | The file exists. Pass overwrite to replace it |
| `editor.image_editor.the_image_could_not_be` | the image could not be prepared for the clipboard | the image couldn't be prepared for the clipboard |
| `editor.image_editor.the_preview_could_not_be` | The preview could not be encoded | The preview couldn't be encoded |
| `editor.image_editor.the_preview_could_not_be_2` | The preview could not be rendered | The preview couldn't be rendered |
| `gnome.bridge.cannot_acquire_selection_grab` | GNOME cannot acquire the selection input grab | GNOME can't acquire the selection input grab |
| `gnome.bridge.cannot_allocate_window_framebuffer` | GNOME could not allocate the window framebuffer | GNOME couldn't allocate the window framebuffer |
| `gnome.bridge.cannot_allocate_window_texture` | GNOME could not allocate the window texture | GNOME couldn't allocate the window texture |
| `gnome.bridge.cannot_freeze_desktop` | GNOME could not freeze the desktop | GNOME couldn't freeze the desktop |
| `gnome.bridge.cannot_freeze_hotkey_source` | GNOME could not freeze the hotkey source | GNOME couldn't freeze the hotkey source |
| `gnome.bridge.native_request_failed` | GNOME native request failed; inspect helper setup | GNOME native request failed. Inspect helper setup |
| `history.deletion.effect_google_drive` | Permanently deletes the selected file from Google Drive (bypassing trash) after checking that its identity, version and checksum still match. Google Drive has no atomic conditional delete, so a file replaced right after the check is still deleted. Share links stop working. / Permanently deletes the selected files from Google Drive (bypassing trash) after checking that their identity, version and checksum still match. Google Drive has no atomic conditional delete, so a file replaced right after the check is still deleted. Share links stop working. | Permanently deletes the selected file from Google Drive without using Trash. Checks identity, version and checksum first. A replacement made just after the check will be deleted. Share links stop working. / Permanently deletes the selected files from Google Drive without using Trash. Checks identity, version and checksum first. A replacement made just after the check will be deleted. Share links stop working. |
| `history.deletion.effect_sftp` | Deletes the selected file via SFTP after checking that it is unchanged. Checks size, modification time and owner, plus file contents for files up to 32 MB. SFTP has no atomic conditional delete, so a file replaced right after the check is still deleted. / Deletes the selected files via SFTP after checking that each is unchanged. Checks size, modification time and owner, plus file contents for files up to 32 MB. SFTP has no atomic conditional delete, so a file replaced right after the check is still deleted. | Deletes the selected file via SFTP after checking size, modification time and owner. Also checks the contents of files up to 32 MB. A replacement made just after the check will be deleted. / Deletes the selected files via SFTP after checking size, modification time and owner. Also checks the contents of files up to 32 MB. A replacement made just after the check will be deleted. |
| `history.model.cancelling_file` | Cancelling this file; the other files go on | Cancelling this file. Other uploads continue |
| `history.window.left_out_code` | %{name}: %{reason}. | — |
| `history.window.none_of_those_items_is` | None of those items is on the History page shown; search or page to them first. | None of those items is on this History page. Search for them or change pages first. |
| `history.window.that_album_not_on_page` | That album is not on the History page shown; search or page to it first. | That album isn't on this History page. Search for it or change pages first. |
| `history.window.that_file_not_on_page` | That file is not on the History page shown; search or page to it first. | That file isn't on this History page. Search for it or change pages first. |
| `history.window.that_upload_not_on_page` | That upload is not on the History page shown; search or page to it first. | That upload isn't on this History page. Search for it or change pages first. |
| `mcp.cli.timeout` | CLI deadline expired; a sent resident action may still run | putgd-cli timed out. An action already sent to put.gd may still run. |
| `mcp.cli.unavailable` | Cannot launch the configured production CLI | Can't launch the configured production CLI |
| `packaging.app_run.kde_permission_failed` | put.gd could not register native KDE capture permission. | put.gd couldn't register native KDE capture permission. |
| `packaging.install.check_failed` | Could not check release availability | Couldn't check release availability |
| `packaging.install.checksums_download_failed` | Could not download SHA256SUMS | Couldn't download SHA256SUMS |
| `packaging.install.install_failed` | Package installation failed (a terminal is required); use --appimage for a user install | Package installation failed (a terminal is required). Use --appimage for a user install |
| `packaging.install.installing_openh264` | put.gd: Installing Cisco OpenH264 for recording; replacing the Fedora placeholder if present. | put.gd: Installing Cisco OpenH264 for recording. Replacing the Fedora placeholder if present. |
| `packaging.install.installing_verified` | Installing %{channel} / %{package}; verifying the release SHA256SUMS before installation. | Installing %{channel} / %{package}. Verifying the release SHA256SUMS before installation. |
| `packaging.install.missing_curl` | Missing curl; install it with your package manager first | Missing curl. Install it with your package manager first |
| `packaging.install.missing_manager` | Missing %{manager}; use --appimage | Missing %{manager}. Use --appimage |
| `packaging.install.missing_sha256sum` | Missing sha256sum; install coreutils first | Missing sha256sum. Install coreutils first |
| `packaging.install.missing_sudo_native` | Missing sudo; install sudo or use --appimage | Missing sudo. Install sudo or use --appimage |
| `packaging.install.needs_glibc_no_version` | AppImage requires glibc 2.39+; use a supported distro or build from source | AppImage requires glibc 2.39+. Use a supported distro or build from source |
| `packaging.install.needs_newer_glibc` | AppImage requires glibc 2.39+ (found %{found}); upgrade your distro or build from source | AppImage requires glibc 2.39+ (found %{found}). Upgrade your distro or build from source |
| `packaging.install.nightly_check_failed` | Could not check nightly release availability | Couldn't check nightly release availability |
| `packaging.install.no_distro_package` | No matching distro package is published; using AppImage. | No matching distro package is published. Using AppImage. |
| `packaging.install.no_download_directory` | Could not create a private download directory | Couldn't create a private download directory |
| `packaging.install.no_stable_download` | No stable %{package} download exists yet; falling back to nightly. | No stable %{package} download exists yet. Falling back to nightly. |
| `packaging.install.omarchy_update_cancelled` | Omarchy system update cancelled; nothing installed | Omarchy system update cancelled. Nothing installed |
| `packaging.install.omarchy_update_declined` | Omarchy system update declined; nothing installed | Omarchy system update declined. Nothing installed |
| `packaging.install.omarchy_update_failed` | Omarchy system update failed; nothing installed | Omarchy system update failed. Nothing installed |
| `packaging.install.openh264_unavailable` | put.gd: Recording needs Cisco OpenH264; fedora-cisco-openh264 is disabled or unavailable. Run: | put.gd: Recording needs Cisco OpenH264. fedora-cisco-openh264 is disabled or unavailable. Run: |
| `packaging.install.openssl_mismatch` | This system's OpenSSL is not the one the native package was built against (%{soname}; Arch derivatives such as Omarchy follow Arch with a delay), so its putgd-cli and S3 and R2 uploads would not load. Using the AppImage. | The native package needs a different OpenSSL (%{soname}). Arch derivatives such as Omarchy may get it later. putgd-cli and uploads to S3 and R2 wouldn't work here. Using the AppImage. |
| `packaging.install.ostree_uses_appimage` | OSTree/Atomic system detected; using AppImage to avoid changing the system image. | OSTree/Atomic system detected. Using AppImage to avoid changing the system image. |
| `packaging.install.pacman_package_not_removed` | The pacman package does not start and could not be removed. Remove it with: sudo pacman -R putgd; then use --appimage | The pacman package won't start. The installer couldn't remove it. Run sudo pacman -R putgd and try again with --appimage |
| `packaging.install.pacman_package_stranded` | The put.gd pacman package installed here cannot run putgd-cli or upload to S3 or R2 on this system. Remove it with: sudo pacman -R putgd (the AppImage now installed replaces it). | The put.gd pacman package installed here can't run putgd-cli or upload to S3 or R2 on this system. Remove it with: sudo pacman -R putgd (the AppImage now installed replaces it). |
| `packaging.install.pacman_probe_failed` | pacman could not check whether %{soname} is installed (exit %{status}); nothing installed | pacman couldn't check for %{soname} (exit %{status}). Installation stopped |
| `packaging.install.plan_apt` | Would run sudo apt install ./putgd-VERSION%{suffix}; package adds the signed pkg.put.gd update repository. Start: putgd | Would run sudo apt install ./putgd-VERSION%{suffix}. Package adds the signed pkg.put.gd update repository. Start: putgd |
| `packaging.install.plan_dnf` | Would run sudo dnf install ./putgd-VERSION%{suffix}; package adds the signed pkg.put.gd update repository. Start: putgd | Would run sudo dnf install ./putgd-VERSION%{suffix}. Package adds the signed pkg.put.gd update repository. Start: putgd |
| `packaging.install.unsupported_architecture` | Unsupported architecture; only x86_64 is published | Unsupported architecture. Only x86_64 is published |
| `packaging.install.using_sudo` | Using sudo only for %{manager} install; sudo and %{manager} may ask for confirmation on your terminal. | Only %{manager} install uses sudo. Both sudo and %{manager} may ask for confirmation in your terminal. |
| `packaging.install.verification_failed` | SHA-256 verification failed; nothing installed. A release may have changed; retry. | SHA-256 verification failed. Nothing installed. A release may have changed. Try again. |
| `platform.async_fd_reader.cannot_configure_nonblocking_native_transfer` | Cannot configure nonblocking native transfer | Can't configure nonblocking native transfer |
| `platform.budgie_clicks.cannot_read_config` | Cannot read labwc's configuration %{path} | Can't read labwc's configuration %{path} |
| `platform.budgie_clicks.cannot_write_config` | Cannot write labwc's configuration %{path} | Can't write labwc's configuration %{path} |
| `platform.budgie_clicks.config_missing` | labwc's configuration %{path} does not exist, so put.gd cannot add the mouse binds that report clicks. | labwc's configuration %{path} does not exist, so put.gd can't add the mouse binds that report clicks. |
| `platform.budgie_clicks.config_read_only` | labwc's configuration %{path} cannot be written, so put.gd cannot add the mouse binds that report clicks. | labwc's configuration %{path} can't be written, so put.gd can't add the mouse binds that report clicks. |
| `platform.budgie_clicks.put_gd_does_not_own` | This put.gd does not own org.putgd.App.Budgie on the session bus, so labwc's mouse binds cannot reach it. | This put.gd does not own org.putgd.App.Budgie on the session bus, so labwc's mouse binds can't reach it. |
| `platform.budgie_clicks.the_session_bus_is_unavailable` | The session bus is unavailable, so labwc's mouse binds cannot reach put.gd. | The session bus is unavailable, so labwc's mouse binds can't reach put.gd. |
| `platform.budgie_shortcuts.cannot_export` | Cannot export %{object_path} on the session bus. | Can't export %{object_path} on the session bus. |
| `platform.capture_process_controller.cannot_allocate_the_capture_image` | Cannot allocate the capture image within its limits | Can't allocate the capture image within its limits |
| `platform.cinnamon_region_capture.cannot_create_a_cinnamon_capture` | Cannot create a private Cinnamon capture directory | Can't create a private Cinnamon capture directory |
| `platform.cinnamon_region_capture.cannot_create_a_cinnamon_capture_2` | Cannot create a private Cinnamon capture file | Can't create a private Cinnamon capture file |
| `platform.cinnamon_region_capture.cannot_decode_cinnamon_desktop_capture` | Cannot decode Cinnamon desktop capture | Can't decode Cinnamon desktop capture |
| `platform.cinnamon_region_capture.cannot_open_the_cinnamon_png` | Cannot open the Cinnamon PNG | Can't open the Cinnamon PNG |
| `platform.cinnamon_region_capture.cannot_read_cinnamon_capture_completion` | Cannot read Cinnamon capture completion | Can't read Cinnamon capture completion |
| `platform.data_control_clipboard.cannot_connect_to_the_wayland` | Cannot connect to the Wayland compositor | Can't connect to the Wayland compositor |
| `platform.data_control_clipboard.cannot_create_a_clipboard_transfer` | Cannot create a clipboard transfer pipe | Can't create a clipboard transfer pipe |
| `platform.data_control_clipboard.clipboard_image_could_not_be` | Clipboard image could not be decoded | Couldn't decode the clipboard image |
| `platform.geometry.cannot_allocate_capture_image` | Cannot allocate capture image | Can't allocate capture image |
| `platform.gnome_adapter.a_saved_hotkey_could_not` | A saved hotkey could not be restored. | Couldn't restore a saved hotkey. |
| `platform.gnome_adapter.gnome_cannot_copy_result_type` | GNOME cannot copy this result type | GNOME can't copy this result type |
| `platform.gnome_adapter.the_gnome_extension_cannot_report` | The GNOME extension cannot report clicks | The GNOME extension can't report clicks |
| `platform.gnome_extension_setup.cannot_copy_name` | cannot copy %{name} | can't copy %{name} |
| `platform.gnome_extension_setup.cannot_create_base` | cannot create %{base} | can't create %{base} |
| `platform.gnome_extension_setup.cannot_create_staging` | cannot create %{staging} | can't create %{staging} |
| `platform.gnome_extension_setup.cannot_remove_the_old_copy` | cannot remove the old copy at %{user_dir} | can't remove the old copy at %{user_dir} |
| `platform.gnome_extension_setup.cannot_replace_user_dir` | cannot replace %{user_dir} | can't replace %{user_dir} |
| `platform.gnome_extension_setup.cannot_write_copy_marker_name` | cannot write %{copy_marker_name} | can't write %{copy_marker_name} |
| `platform.gnome_extension_setup.cannot_write_user_dir` | cannot write %{user_dir} | can't write %{user_dir} |
| `platform.gnome_extension_setup.extension_failed` | GNOME Shell could not start the put.gd extension. | GNOME Shell couldn't start the put.gd extension. |
| `platform.gnome_extension_setup.extension_failed_with` | GNOME Shell could not start the put.gd extension: %{error} | GNOME Shell couldn't start the put.gd extension: %{error} |
| `platform.gnome_extension_setup.extension_list_unchanged` | put.gd could not change GNOME's extension list (%{reason}). | put.gd couldn't change GNOME's extension list (%{reason}). |
| `platform.gnome_extension_setup.install_failed` | put.gd could not install its GNOME extension: %{reason}. | put.gd couldn't install its GNOME extension: %{reason}. |
| `platform.hyprland_clicks.hyprland_session_cannot_run_put` | This Hyprland session cannot run put.gd's Lua binds, so recordings cannot highlight clicks. | This Hyprland session can't run put.gd's Lua binds, so recordings can't highlight clicks. |
| `platform.hyprland_clicks.hyprlands_sockets_are_not_reachable` | Hyprland's sockets are not reachable, so put.gd cannot watch clicks. | Hyprland's sockets are not reachable, so put.gd can't watch clicks. |
| `platform.hyprland_clicks.lua_bind_refused` | Hyprland did not run put.gd's Lua bind, so recordings cannot highlight clicks here: %{reply} | Hyprland did not run put.gd's Lua bind, so recordings can't highlight clicks here: %{reply} |
| `platform.hyprland_ipc.cannot_connect` | Cannot connect to Hyprland's IPC socket: %{error} | Can't connect to Hyprland's IPC socket: %{error} |
| `platform.hyprland_shortcuts.cannot_connect_to_the_wayland` | Cannot connect to the Wayland compositor for hotkeys. | Can't connect to the Wayland compositor for hotkeys. |
| `platform.hyprland_shortcuts.keypad_keys_cannot_be_bound` | Keypad keys cannot be bound on Hyprland. | Keypad keys can't be bound on Hyprland. |
| `platform.image_copy_capture.cannot_allocate_the_capture_buffer` | Cannot allocate the capture buffer | Can't allocate the capture buffer |
| `platform.image_copy_capture.cannot_connect_to_the_wayland` | Cannot connect to the Wayland compositor for image capture | Can't connect to the Wayland compositor for image capture |
| `platform.image_copy_capture.cannot_map_the_capture_buffer` | Cannot map the capture buffer | Can't map the capture buffer |
| `platform.image_copy_capture.cannot_read_the_capture_buffer` | Cannot read the capture buffer | Can't read the capture buffer |
| `platform.image_copy_capture.cannot_turn_the_capture_upright` | Cannot turn the capture upright | Can't turn the capture upright |
| `platform.image_copy_capture.the_compositor_could_not_copy` | The compositor could not copy the frame | The compositor couldn't copy the frame |
| `platform.kde_shortcuts.a_saved_hotkey_could_not` | A saved hotkey could not be restored. | Couldn't restore a saved hotkey. |
| `platform.kde_source_adapter.kwin_could_not_verify_the` | KWin could not verify the captured window identity | KWin couldn't verify the captured window identity |
| `platform.kwin_capture.cannot_create_screenshot_transfer_pipe` | Cannot create screenshot transfer pipe | Can't create screenshot transfer pipe |
| `platform.kwin_click_effect.kwin_could_not_load_its` | KWin could not load its Mouse Click Animation effect. | KWin couldn't load its Mouse Click Animation effect. |
| `platform.kwin_transfer.cannot_allocate_the_kwin_image` | Cannot allocate the KWin image | Can't allocate the KWin image |
| `platform.kwin_windows.cannot_receive_kwins_answer` | Cannot receive KWin's answer | Can't receive KWin's answer |
| `platform.kwin_windows.cannot_write_the_kwin_script` | Cannot write the KWin script | Can't write the KWin script |
| `platform.kwin_windows.kwin_could_not_run_the` | KWin could not run the window-list script | KWin couldn't run the window-list script |
| `platform.kwin_windows.the_session_bus_is_unavailable` | The session bus is unavailable | The session bus is unavailable. |
| `platform.labwc_bridge_backend.cannot_read` | Cannot read %{path} | Can't read %{path} |
| `platform.labwc_bridge_backend.gsettings_could_not_start` | gsettings could not start | Couldn't start gsettings |
| `platform.native_region_overlay.cannot_initialize_region_selection` | Cannot initialize region selection | Can't initialize region selection |
| `platform.region_process.the_region_helper_could_not` | The region helper could not complete selection | The region helper couldn't complete selection |
| `platform.region_protocol.cannot_share_the_frozen_frames` | Cannot share the frozen frames with the region helper | Can't share the frozen frames with the region helper |
| `platform.toplevel_mapping.cannot_connect_to_the_wayland` | Cannot connect to the Wayland compositor to confirm the window | Can't connect to the Wayland compositor to confirm the window |
| `platform.toplevel_mapping.hyprland_could_not_map_the` | Hyprland could not map the active window's capture handle | Hyprland couldn't map the active window's capture handle |
| `platform.virtual_pointer.cannot_connect_to_the_wayland` | Cannot connect to the Wayland display | Can't connect to the Wayland display |
| `platform.virtual_pointer.zwlr_pointer_manager_v1_version` | zwlr_virtual_pointer_manager_v1 version 1 cannot map a pointer to one of several outputs | zwlr_virtual_pointer_manager_v1 version 1 can't map a pointer to one of several outputs |
| `platform.wayland_outputs.cannot_connect_to_the_wayland` | Cannot connect to the Wayland compositor for output discovery | Can't connect to the Wayland compositor for output discovery |
| `platform.x11_capture.cannot_discover_enabled_x11_outputs` | Cannot discover enabled X11 outputs | Can't discover enabled X11 outputs |
| `platform.x11_clipboard.cannot_establish_clipboard_server_time` | Cannot establish clipboard server time | Can't establish clipboard server time |
| `platform.x11_clipboard.cannot_read_the_clipboard_selection` | Cannot read the clipboard selection response | Can't read the clipboard selection response |
| `platform.x11_shortcuts.a_saved_hotkey_could_not` | A saved hotkey could not be restored. | Couldn't restore a saved hotkey. |
| `platform.x11_shortcuts.hotkeys_cannot_be_paused_in` | Hotkeys cannot be paused in this session. | Hotkeys can't be paused in this session. |
| `platform.x11_shortcuts.hotkeys_could_not_be_restored` | Hotkeys could not be restored. | Hotkeys couldn't be restored. |
| `record.av_sync.cannot_allocate_a_frame` | Cannot allocate a frame | Can't allocate a frame |
| `record.av_sync.cannot_allocate_audio` | Cannot allocate audio | Can't allocate audio |
| `record.av_sync.cannot_allocate_the_encoder` | Cannot allocate the encoder | Can't allocate the encoder |
| `record.av_sync.cannot_configure_the_decoder` | Cannot configure the decoder | Can't configure the decoder |
| `record.av_sync.cannot_convert_the_audio` | Cannot convert the audio | Can't convert the audio |
| `record.av_sync.cannot_create_the_marker_file` | Cannot create the marker file | Can't create the marker file |
| `record.av_sync.cannot_finish_the_marker_file` | Cannot finish the marker file | Can't finish the marker file |
| `record.av_sync.cannot_open_the_clip` | Cannot open the clip | Can't open the clip |
| `record.av_sync.cannot_open_the_decoder` | Cannot open the decoder | Can't open the decoder |
| `record.av_sync.cannot_open_the_encoder` | Cannot open the encoder | Can't open the encoder |
| `record.av_sync.cannot_read_the_clips_streams` | Cannot read the clip's streams | Can't read the clip's streams |
| `record.av_sync.cannot_write_a_marker_packet` | Cannot write a marker packet | Can't write a marker packet |
| `record.av_sync.cannot_write_the_marker_file` | Cannot write the marker file | Can't write the marker file |
| `record.av_sync.cannot_write_the_marker_header` | Cannot write the marker header | Can't write the marker header |
| `record.av_sync.the_clip_has_no_audio` | The clip has no audio stream; record with system audio | The clip has no audio stream. Record with system audio |
| `record.clip_exporter.cannot_allocate_a_filter_graph` | Cannot allocate a filter graph | Can't allocate a filter graph |
| `record.clip_exporter.cannot_allocate_a_frame_the` | Cannot allocate a frame for the GIF palette | Can't allocate a frame for the GIF palette |
| `record.clip_exporter.cannot_allocate_audio` | Cannot allocate audio | Can't allocate audio |
| `record.clip_exporter.cannot_allocate_the_audio_queue` | Cannot allocate the audio queue | Can't allocate the audio queue |
| `record.clip_exporter.cannot_allocate_the_frame` | Cannot allocate the frame | Can't allocate the frame |
| `record.clip_exporter.cannot_build_the_gif_palette` | Cannot build the GIF palette graph | Can't build the GIF palette graph |
| `record.clip_exporter.cannot_build_the_gif_palette_2` | Cannot build the GIF palette | Can't build the GIF palette |
| `record.clip_exporter.cannot_configure_the_audio_filter` | Cannot configure the audio filter graph | Can't configure the audio filter graph |
| `record.clip_exporter.cannot_configure_the_video_filter` | Cannot configure the video filter graph | Can't configure the video filter graph |
| `record.clip_exporter.cannot_convert_the_frame` | Cannot convert the frame | Can't convert the frame |
| `record.clip_exporter.cannot_create_the_audio_sink` | Cannot create the audio sink | Can't create the audio sink |
| `record.clip_exporter.cannot_create_the_audio_source` | Cannot create the audio source | Can't create the audio source |
| `record.clip_exporter.cannot_create_the_audio_stream` | Cannot create the audio stream | Can't create the audio stream |
| `record.clip_exporter.cannot_create_the_output_container` | Cannot create the output container | Can't create the output container |
| `record.clip_exporter.cannot_create_the_palette_source` | Cannot create the palette source | Can't create the palette source |
| `record.clip_exporter.cannot_create_the_video_sink` | Cannot create the video sink | Can't create the video sink |
| `record.clip_exporter.cannot_create_the_video_source` | Cannot create the video source | Can't create the video source |
| `record.clip_exporter.cannot_create_the_video_stream` | Cannot create the video stream | Can't create the video stream |
| `record.clip_exporter.cannot_cut_the_clip_audio` | Cannot cut the clip audio | Can't cut the clip audio |
| `record.clip_exporter.cannot_decode_the_clip_audio` | Cannot decode the clip audio | Can't decode the clip audio |
| `record.clip_exporter.cannot_decode_the_working_clip` | Cannot decode the working clip | Can't decode the working clip |
| `record.clip_exporter.cannot_finish_the_output_file` | Cannot finish the output file | Can't finish the output file |
| `record.clip_exporter.cannot_keep_a_decoded_frame` | Cannot keep a decoded frame | Can't keep a decoded frame |
| `record.clip_exporter.cannot_keep_a_frame_the` | Cannot keep a frame for the GIF palette | Can't keep a frame for the GIF palette |
| `record.clip_exporter.cannot_load_the_gif_palette` | Cannot load the GIF palette | Can't load the GIF palette |
| `record.clip_exporter.cannot_open_the_audio_encoder` | Cannot open the audio encoder | Can't open the audio encoder |
| `record.clip_exporter.cannot_open_the_video_encoder_name` | Cannot open the video encoder %{encoder} | Can't open the video encoder %{encoder} |
| `record.clip_exporter.cannot_open_the_working_clip` | Cannot open the working clip | Can't open the working clip |
| `record.clip_exporter.cannot_queue_the_clip_audio` | Cannot queue the clip audio | Can't queue the clip audio |
| `record.clip_exporter.cannot_read_the_audio_queue` | Cannot read the audio queue | Can't read the audio queue |
| `record.clip_exporter.cannot_read_the_working_clip` | Cannot read the working clip | Can't read the working clip |
| `record.clip_exporter.cannot_reopen_the_working_clip` | Cannot reopen the working clip | Can't reopen the working clip |
| `record.clip_exporter.cannot_write_the_output_file` | Cannot write the output file | Can't write the output file |
| `record.clip_exporter.cannot_write_the_output_header` | Cannot write the output header | Can't write the output header |
| `record.encoder_check.the_appimage_tries_your_graphics` | The AppImage tries your graphics driver's encoder (VA-API or NVIDIA NVENC) and then its own x264, and neither started here. Use the put.gd DEB or RPM package, and please report this. | Neither your graphics driver's encoder (VA-API or NVIDIA NVENC) nor the AppImage's x264 encoder started. Use the put.gd DEB or RPM package and report the problem. |
| `record.filmstrip.cannot_convert_the_frame` | Cannot convert the frame | Can't convert the frame |
| `record.filmstrip.cannot_decode_the_working_clip` | Cannot decode the working clip | Can't decode the working clip |
| `record.filmstrip.cannot_open_the_working_clip` | Cannot open the working clip | Can't open the working clip |
| `record.filmstrip.cannot_open_the_working_clip_reason` | Cannot open the working clip: %{reason} | Can't open the working clip: %{reason} |
| `record.filmstrip.cannot_read_the_working_clip_reason` | Cannot read the working clip: %{reason} | Can't read the working clip: %{reason} |
| `record.frame_tap.the_frame_source_could_not_be_built` | The frame source could not be built: %{reason} | The frame source couldn't be built: %{reason} |
| `record.frame_tap.the_frame_source_could_not_be_started` | The frame source could not be started | The frame source couldn't be started |
| `record.frame_tap.the_frame_source_could_not_be_started_reason` | The frame source could not be started: %{reason} | The frame source couldn't be started: %{reason} |
| `record.frame_tap.the_source_could_not_be` | the source could not be started again at a lower rate | the source couldn't be started again at a lower rate |
| `record.frame_tap.the_stream_could_not_be` | the stream could not be linked again | the stream couldn't be linked again |
| `record.image_copy_source.cannot_allocate_capture_buffers` | Cannot allocate capture buffers | Can't allocate capture buffers |
| `record.image_copy_source.cannot_connect_to_the_wayland` | Cannot connect to the Wayland compositor | Can't connect to the Wayland compositor |
| `record.image_copy_source.the_recording_source_could_not` | The recording source could not be created | The recording source couldn't be created |
| `record.kde_fake_input.cannot_connect_to_the_wayland` | Cannot connect to the Wayland display | Can't connect to the Wayland display |
| `record.media_probe.screen_recording_needs_an_h` | Screen recording needs an H.264 decoder, and FFmpeg cannot open one here. | Screen recording needs an H.264 decoder, and FFmpeg can't open one here. |
| `record.microphones.the_microphone_could_not_be` | the microphone could not be opened | the microphone couldn't be opened |
| `record.mutter_screen_cast.mutter_could_not_start_the_screen_cast` | Mutter could not start the screen cast: %{reason} | Mutter couldn't start the screen cast: %{reason} |
| `record.poster.cannot_decode_the_video` | Cannot decode the video | Can't decode the video |
| `record.poster.cannot_read_the_video` | Cannot read the video | Can't read the video |
| `record.record_session.cannot_encode_the_preview` | Cannot encode the preview | Can't encode the preview |
| `record.record_session.system_audio_cannot_be_recorded` | System audio cannot be recorded here | System audio can't be recorded here |
| `record.record_session.the_compositor_has_reported_no` | The compositor has reported no pointer position for this recording (labwc reports it only for an output with a hardware cursor), so clicks cannot be highlighted | The compositor has reported no pointer position for this recording (labwc reports it only for an output with a hardware cursor), so clicks can't be highlighted |
| `record.recording_pipeline.the_microphone_could_not_be` | The microphone could not be opened | Couldn't open the microphone |
| `record.review_window.name_selected_width_height_at` | %{name} selected: %{width} × %{height} at %{x}, %{y}. Arrows move, Shift+arrows resize, Ctrl+arrows 10 px; Delete removes, Escape deselects. | %{name} selected: %{width} × %{height} at %{x}, %{y}. Arrows move, Shift+arrows resize, Ctrl+arrows 10 px. Delete removes, Escape deselects. |
| `record.review_window.skimming_is_off_s_turn` | Skimming is off (S); turn it on with setSkimming first | Skimming is off (S). Turn it on with setSkimming first |
| `record.review_window.snap_edges_to_the_playhead` | Snap edges to the playhead, trim ends, cuts, covers and the selection (N); hold Ctrl while dragging to place freely | Snap to the playhead, trim ends, cuts, covers and selection (N). Hold Ctrl to drag freely. |
| `record.review_window.the_discard_confirmation_is_open` | The discard confirmation is open; answer it first (keepReviewing or confirmDiscard) | The discard confirmation is open. Answer it first (keepReviewing or confirmDiscard) |
| `record.review_window.the_picture_is_at_fit` | The picture is at Fit; set viewerZoom actual before panning | The picture is at Fit. Set viewerZoom actual before panning |
| `record.review_window.the_save_copy_dialog_is` | The Save copy dialog is open; close it first (closeFileDialog) | The Save copy dialog is open. Close it first (closeFileDialog) |
| `record.review_window.the_timeline_is_being_dragged` | The timeline is being dragged; zoom is ignored until the drag ends | Finish dragging the timeline before zooming |
| `record.scroll_capture.scroll_stopped_where_the_page` | auto-scroll stopped where the page showed nothing: a blank stretch taller than the region looks like the end of the page; if the page goes on, scroll past it yourself | auto-scroll stopped at a blank area taller than the region. If the page continues, scroll past the blank area yourself |
| `record.scroll_capture.the_capture_could_not_be` | The capture could not be written to its staging file | The capture couldn't be written to its staging file |
| `record.scroll_capture.the_capture_was_finished_put` | the capture was finished while put.gd could not find its place on the page; the image ends where it last could | the capture ended while put.gd had lost its place. The image ends at the last matching frame |
| `record.scroll_capture.the_captures_staging_file_could_not` | The capture's staging file could not be read | The capture's staging file couldn't be read |
| `record.scroll_injectors.zwlr_pointer_manager_v1_version` | zwlr_virtual_pointer_manager_v1 version 1 cannot map a pointer to one of several outputs | zwlr_virtual_pointer_manager_v1 version 1 can't map a pointer to one of several outputs |
| `record.scroll_session.the_page_never_came_to` | the page never came to rest on the way to the top, so its top cannot be told | the page kept moving, so put.gd couldn't confirm the top |
| `record.x11_scroll_injector.cannot_connect_to_the_x11` | Cannot connect to the X11 display | Can't connect to the X11 display |
| `record.x11_targets.cannot_connect_to_the_x11` | Cannot connect to the X11 display | Can't connect to the X11 display |
| `resident.app_image_install.cannot_prepare_the_version_beside` | Cannot prepare the new version beside the AppImage. | Can't prepare the new version beside the AppImage. |
| `resident.diagnostics_bundle.anyone_with_the_link_can_2` | Anyone with the link can download this package until your Uguu server removes it. put.gd can't delete it; delete it on the server when it is no longer needed. | Anyone with the link can download this package until your Uguu server removes it. put.gd can't delete it. Delete it on the server when you're done. |
| `resident.diagnostics_bundle.cannot_create_the_diagnostics_folder` | Cannot create the diagnostics folder | Can't create the diagnostics folder |
| `resident.diagnostics_bundle.cannot_write_the_diagnostics_package` | Cannot write the diagnostics package | Can't write the diagnostics package |
| `resident.diagnostics_bundle.resident_cannot_test_destinations` | This resident cannot test destinations. | This instance of put.gd can't test destinations. |
| `resident.file_manager_integration.cannot_move_a_changed_file` | Cannot move a changed file manager entry aside | Can't move a changed file manager entry aside |
| `resident.file_manager_integration.cannot_move_a_changed_file_2` | Cannot move a changed file manager script aside | Can't move a changed file manager script aside |
| `resident.file_manager_integration.cannot_move_a_replaced_file` | Cannot move a replaced file manager entry aside | Can't move a replaced file manager entry aside |
| `resident.file_manager_integration.cannot_remove_a_file_manager` | Cannot remove a file manager entry | Can't remove a file manager entry |
| `resident.file_manager_integration.cannot_remove_the_file_manager` | Cannot remove the file manager record | Can't remove the file manager record |
| `resident.file_manager_integration.cannot_remove_the_file_managers` | Cannot remove the file manager's encrypted-entry marker | Can't remove the file manager's encrypted-entry marker |
| `resident.file_manager_integration.cannot_remove_the_file_managers_2` | Cannot remove the file manager's images-only marker | Can't remove the file manager's images-only marker |
| `resident.file_manager_integration.cannot_update_the_appimages_file` | Cannot update the AppImage's file manager record | Can't update the AppImage's file manager record |
| `resident.file_manager_integration.cannot_update_the_appimages_file_2` | Cannot update the AppImage's file manager launcher | Can't update the AppImage's file manager launcher |
| `resident.file_manager_integration.cannot_write_a_file_manager` | Cannot write a file manager entry | Can't write a file manager entry |
| `resident.file_manager_integration.cannot_write_cosmic_files_context` | Cannot write COSMIC Files' context actions | Can't write COSMIC Files' context actions |
| `resident.file_manager_integration.cannot_write_the_file_manager` | Cannot write the file manager launcher | Can't write the file manager launcher |
| `resident.file_manager_integration.cannot_write_the_file_manager_2` | Cannot write the file manager record | Can't write the file manager record |
| `resident.file_manager_integration.cannot_write_the_file_manager_3` | Cannot write the file manager version stamp | Can't write the file manager version stamp |
| `resident.file_manager_integration.cannot_write_the_file_managers` | Cannot write the file manager's encrypted-entry marker | Can't write the file manager's encrypted-entry marker |
| `resident.file_manager_integration.cannot_write_the_file_managers_2` | Cannot write the file manager's images-only marker | Can't write the file manager's images-only marker |
| `resident.helper_supervisor.recording_cannot_bootstrap` | Cannot bootstrap the recording helper | Can't initialize the recording helper |
| `resident.helper_supervisor.recording_cannot_send_appearance` | Cannot send the appearance to the recording helper | Can't send the appearance to the recording helper |
| `resident.helper_supervisor.recording_cannot_send_command` | Cannot send a command to the recording helper | Can't send a command to the recording helper |
| `resident.helper_supervisor.recording_not_started` | The recording helper could not be started | Couldn't start the recording helper |
| `resident.helper_supervisor.scroll_cannot_bootstrap` | Cannot bootstrap the scroll capture helper | Can't initialize the scrolling capture helper |
| `resident.helper_supervisor.scroll_cannot_send_appearance` | Cannot send the appearance to the scroll capture helper | Can't send the appearance to the scroll capture helper |
| `resident.helper_supervisor.scroll_cannot_send_command` | Cannot send a command to the scroll capture helper | Can't send a command to the scroll capture helper |
| `resident.helper_supervisor.scroll_not_started` | The scroll capture helper could not be started | Couldn't start the scrolling capture helper |
| `resident.history_service.effect_data_kept` | %{effect} The encrypted link's data file beside it stays at the destination, because put.gd can't delete it safely there. It holds only encrypted data. Someone who saved the page and has the full link (and its passphrase, if it has one) can still open it until you delete the file there yourself. | %{effect} put.gd can't safely delete the encrypted data file. Anyone with the saved page, full link and any required passphrase can still open it until you delete that file at the destination. |
| `resident.history_service.effect_data_kept_because` | %{effect} The encrypted link's data file beside it stays at the destination, because put.gd can't delete it safely there. %{reason} It holds only encrypted data. Someone who saved the page and has the full link (and its passphrase, if it has one) can still open it until you delete the file there yourself. | %{effect} put.gd can't safely delete the encrypted data file. %{reason} Anyone with the saved page, full link and any required passphrase can still open it until you delete that file at the destination. |
| `resident.history_service.the_file_exists_pass_overwrite` | The file exists; pass overwrite to replace it | The file exists. Pass overwrite to replace it |
| `resident.history_service.the_qr_code_could_not` | The QR code could not be encoded | Couldn't encode the QR code |
| `resident.history_service.the_qr_code_could_not_2` | The QR code could not be saved | Couldn't save the QR code |
| `resident.local_server.cannot_create_runtime_directory` | Cannot create runtime directory | Can't create runtime directory |
| `resident.local_server.cannot_establish_whether_the_existing` | Cannot establish whether the existing session is stale | Can't tell whether the existing session is still running |
| `resident.local_server.cannot_listen_on_user_session` | Cannot listen on user session socket | Can't listen on user session socket |
| `resident.local_server.cannot_remove_stale_session_socket` | Cannot remove stale session socket | Can't remove stale session socket |
| `resident.local_server.cannot_restrict_runtime_permissions` | Cannot restrict runtime permissions | Can't restrict runtime permissions |
| `resident.local_server.resident_cannot_create_diagnostics_packages` | This resident cannot create diagnostics packages | This instance of put.gd can't create diagnostics packages |
| `resident.local_server.resident_cannot_import_an_uploader` | This resident cannot import an uploader file | This instance of put.gd can't import an uploader file |
| `resident.local_server.resident_cannot_manage_paddleocr_models` | This resident cannot manage PaddleOCR models | This instance of put.gd can't manage PaddleOCR models |
| `resident.local_server.resident_cannot_open_a_file` | This resident cannot open a file manager | This instance of put.gd can't open a file manager |
| `resident.local_server.resident_cannot_open_links` | This resident cannot open links | This instance of put.gd can't open links |
| `resident.login_startup.cannot_configure_the_user_login` | Cannot configure the user login startup monitor | Can't configure the user login startup monitor |
| `resident.login_startup.cannot_create_login_startup_directory` | Cannot create login startup directory | Can't create login startup directory |
| `resident.login_startup.cannot_create_login_startup_script` | Cannot create login startup script directory | Can't create login startup script directory |
| `resident.login_startup.cannot_read_login_startup_entry` | Cannot read login startup entry | Can't read login startup entry |
| `resident.login_startup.cannot_read_login_startup_script` | Cannot read login startup script | Can't read login startup script |
| `resident.login_startup.cannot_remove_login_startup_entry` | Cannot remove login startup entry | Can't remove login startup entry |
| `resident.login_startup.cannot_remove_login_startup_script` | Cannot remove login startup script | Can't remove login startup script |
| `resident.operation_service.already_sent_network_requests_cannot` | Already sent network requests cannot be rolled back | Requests already sent can't be undone |
| `resident.operation_service.automatic_cleanup_left` | Automatic cleanup could not cancel %{uploads}. %{advice} put.gd tries again at each cleanup. | Automatic cleanup couldn't cancel %{uploads}. %{advice} put.gd tries again at each cleanup. |
| `resident.operation_service.cannot_create_the_journal_lock` | Cannot create the journal lock file | Can't create the journal lock file |
| `resident.operation_service.cannot_read_image_file` | Cannot read this image file | Can't read this image file |
| `resident.operation_service.cannot_read_the_image_file` | Cannot read the image file | Can't read the image file |
| `resident.operation_service.cleanup_left` | Cleanup could not cancel %{uploads}. %{advice} put.gd tries again at each cleanup. | Cleanup couldn't cancel %{uploads}. %{advice} put.gd tries again at each cleanup. |
| `resident.operation_service.desktop_cannot_read_source` | This desktop cannot read this source | This desktop can't read this source |
| `resident.operation_service.insecure_encrypted_link` | The destination answered with a plain http link, so put.gd didn't give out this encrypted link: on plain http anyone on the network path could replace the page. Its key was forgotten, so what was uploaded can't be opened; Delete removes it. Check the destination's link address, then select Test upload and link in %{page}. | The destination returned a plain HTTP link. Anyone on the network could replace the page. put.gd withheld the link and forgot its key. Select Delete from destination… in History. Check the address and select Test upload and link in %{page}. |
| `resident.operation_service.only_file_stops_already_sent` | Only this file stops; already sent network requests cannot be rolled back | Stops only this file. Requests already sent can't be undone |
| `resident.operation_service.sign_in_to_dropbox_again` | Sign in to Dropbox again if needed; unfinished Dropbox upload sessions expire automatically after 48 hours. | Sign in to Dropbox again if needed. Unfinished Dropbox upload sessions expire automatically after 48 hours. |
| `resident.operation_service.sign_in_to_google_drive` | Sign in to Google Drive again if needed; unfinished resumable upload sessions expire automatically after a week. | Sign in to Google Drive again if needed. Unfinished resumable upload sessions expire automatically after a week. |
| `resident.operation_service.text_recognition_stops_nothing_is` | Text recognition stops; nothing is copied | Stops text recognition before copying |
| `resident.operation_service.the_cached_preview_is_invalid` | The cached preview is invalid and could not be safely removed | The cached preview is invalid and couldn't be safely removed |
| `resident.operation_service.the_image_preview_could_not` | The image preview could not be made | Couldn't create the image preview |
| `resident.operation_service.the_selection_ends_nothing_is` | The selection ends; nothing is copied | Ends selection without copying |
| `resident.recording_helper_backend.the_microphone_list_could_not` | The microphone list could not be read. | Couldn't list microphones. |
| `resident.recording_service.cannot_write_the_copy` | Cannot write the copy | Can't write the copy |
| `resident.recording_service.desktop_does_not_list_windows` | This desktop does not list windows for recording; a window target without an identity records the focused window | This desktop doesn't list windows for recording. A window target without an identity records the focused window |
| `resident.recording_service.no_external_window_has_focus` | No external window has focus; focus one or pass its identity from recording.windows | No external window has focus. Focus one or pass its identity from recording.windows |
| `resident.recording_service.no_external_window_has_identity` | No external window has this identity; recording.windows lists them | No external window has this identity. Use recording.windows to list windows |
| `resident.recording_service.put_gds_own_windows_are_not` | put.gd's own windows are not recorded; focus another window or pass its identity from recording.windows | put.gd's own windows are not recorded. Focus another window or pass its identity from recording.windows |
| `resident.recording_service.recording_stopped_at_at_because_4` | Recording stopped at %{at} because it reached the Largest file limit (%{max_file}, stopping at %{budget} to leave room to finish). Raise Largest file in Settings → Advanced → Resource limits to record longer. The clip so far is ready for review. | Recording stopped at %{at} to leave room to finish (%{budget} of %{max_file}). Review the clip now. To record longer, raise Largest file in Settings → Advanced → Resource limits. |
| `resident.recording_service.the_edit_revision_moved_inspect` | The edit revision moved; inspect and retry | The edit changed. Inspect it and try again |
| `resident.recording_service.the_file_already_exists_pass` | The file already exists; pass overwrite to replace it | The file already exists. Pass overwrite to replace it |
| `resident.recording_service.the_recording_helper_stopped_responding` | The recording helper stopped responding, so the recording could not be kept | The recording helper stopped responding, so the recording couldn't be kept |
| `resident.scroll_capture_service.could_not_reach_the_top` | Could not reach the top of the page. The image starts partway down. | Couldn't reach the top of the page. The image starts partway down. |
| `resident.stdio_device.cannot_open_interface_control_pipes` | Cannot open interface control pipes | Can't open interface control pipes |
| `resident.storage_locations.cannot_create_the_journal_lock` | Cannot create the journal lock file | Can't create the journal lock file |
| `resident.storage_locations.cannot_create_the_put_gd` | Cannot create the put.gd data folder | Can't create the put.gd data folder |
| `resident.storage_locations.cannot_remove_the_emptied_staging` | Cannot remove the emptied staging folder | Can't remove the emptied staging folder |
| `resident.storage_locations.cannot_resolve_the_put_gd` | Cannot resolve the put.gd configuration and data folders | Can't resolve the put.gd configuration and data folders |
| `resident.ui_process_controller.the_window_could_not_be` | The window could not be opened. Try opening it again from the tray. | Couldn't open the window. Try opening it again from the tray. |
| `resident.update_service.cannot_start_the_update_check` | Cannot start the update check. | Can't start the update check. |
| `resident.update_service.cannot_start_the_update_install` | Cannot start the update install. | Can't start the update install. |
| `resident.update_service.confirm_switch` | This is a switch to %{channel} %{version}; confirm it with channel: "%{channel}". | This is a switch to %{channel} %{version}. Confirm it with channel: "%{channel}". |
| `resident.update_service.switch_older` | %{channel} %{version} is older than this build (%{current}); switching to it needs allowOlder: true. | %{channel} %{version} is older than this build (%{current}). Switching to it needs allowOlder: true. |
| `resident.update_service.the_software_updater_could_not` | The software updater could not be started. | Couldn't start the software updater. |
| `resident.upload_client.cannot_exchange_a_complete_response` | Cannot exchange a complete response with the resident | Couldn't get a complete reply from put.gd |
| `settings.catbox_panel.third_party_host_you_dont` | Public third-party host you don't control — anyone with the link can view uploads. Anonymous uploads expire after 2 years of inactivity and can't be deleted; add your Catbox userhash for permanent uploads with History deletion. | Public third-party host you don't control — anyone with the link can view uploads. Anonymous uploads expire after 2 years of inactivity and can't be deleted. Add your userhash for permanent uploads you can delete from History. |
| `settings.custom_uploader_panel.choose_the_sxcu_file_your` | Choose the .sxcu file your service gave you, or paste its contents. Tokens in it stay in this window until you store them; they are never written to the configuration file. | Choose your service's .sxcu file or paste its contents. Tokens stay in this window until you store them. put.gd never writes them to the configuration file. |
| `settings.dropbox_panel.optional_client_app_key_from` | Optional public-client App key from the Dropbox App Console (App folder access, PKCE — no app secret needed). Kept in your keychain or session memory only; never saved in settings. | Optional public-client App key from the Dropbox App Console (App folder access, PKCE — no app secret needed). Stored only in your keychain or in memory for this session. |
| `settings.encrypted_links_panel.unlock_reads_a_passphrase_saved` | Unlock reads a passphrase saved to the keychain; this one is kept for this session only | Unlock reads a saved passphrase from the keychain. This passphrase lasts only for this session. |
| `settings.error_log_page.a_clear_confirmation_is_already` | A Clear confirmation is already open; confirm or cancel it first. | A Clear confirmation is already open. Confirm or cancel it first. |
| `settings.error_log_page.a_step_entry_is_still` | A step for this entry is still running; inspect until it ends. | A step for this entry is still running. Inspect until it ends. |
| `settings.gcs_panel.google_cloud_service_account_json` | Google Cloud Service Account JSON key. Kept in your keychain or session memory only; never saved in settings. | Google Cloud Service Account JSON key. Stored only in your keychain or in memory for this session. |
| `settings.gdrive_panel.desktop_app_oauth_client_json` | Desktop app OAuth client JSON ("installed") from Google Cloud Console. Kept in your keychain or session memory only; never saved in settings. | Desktop app OAuth client JSON ("installed") from Google Cloud Console. Stored only in your keychain or in memory for this session. |
| `settings.imgur_panel.imgur_doesnt_give_apps_like` | Imgur doesn't give apps like put.gd access to its upload API, so put.gd uploads through imgur.com's own upload page in a real browser on your computer. When Imgur changes that page, uploads can break until put.gd is updated. Expect this destination to be less reliable than the others. | Imgur doesn't give put.gd API access. Uploads use Imgur's website in a browser on this computer. Site changes can break uploads until put.gd is updated. |
| `settings.settings_dav.the_destination_could_not_be` | The destination could not be added. | Couldn't add the destination. |
| `settings.settings_dropbox.the_destination_could_not_be` | The destination could not be added. | Couldn't add the destination. |
| `settings.settings_gdrive.the_destination_could_not_be` | The destination could not be added. | Couldn't add the destination. |
| `settings.settings_imgur.the_destination_could_not_be` | The destination could not be added. | Couldn't add the destination. |
| `settings.settings_window.action_is_inspect_show_page` | action is inspect or show; page is General, Capture, Output, Text, Shortcuts, Advanced or Errors. | Set action to inspect or show. Set page to General, Capture, Output, Text, Shortcuts, Advanced or Errors. |
| `settings.settings_window.destination_not_added` | The destination could not be added. | Couldn't add the destination. |
| `settings.settings_window.encrypted_links_wasnt_saved_settings` | Encrypted links wasn't saved. Settings stopped saving; see its message. | Couldn't save Encrypted links. Settings stopped saving changes. Check the message in Settings. |
| `settings.settings_window.no_failed_uploads_in_period` | No failed uploads in this period; the log is still included. | No failed uploads in this period. The package still includes the log. |
| `settings.settings_window.once_a_day_posts_this_version` | Once a day, sends app.put.gd this put.gd version and five yes-or-no answers: first this week, first this month, first ever, updated since the last count, and counted last month. No ID, settings, system, desktop or language details are sent. app.put.gd adds them to the public totals at app.put.gd/versions and keeps no request or IP address. | Daily for app.put.gd/versions: version, first count ever, first this week, first this month, updated since last count, counted last month. No ID, settings, system, desktop or language details. app.put.gd stores no requests or IP addresses. |
| `settings.settings_window.package_includes_reports` | This package includes %{count} false-alarm report, with pictures of your screen and the text read from them, which can show anything that was on screen. Apart from those, credentials, tokens, signed links, file contents, screenshots, and clipboard text are never included. / This package includes %{count} false-alarm reports, with pictures of your screen and the text read from them, which can show anything that was on screen. Apart from those, credentials, tokens, signed links, file contents, screenshots, and clipboard text are never included. | This package includes %{count} false-alarm report with screenshots and recognized text. These can reveal anything on screen. The rest of the package excludes credentials, tokens, signed links, file contents, screenshots and clipboard text. / This package includes %{count} false-alarm reports with screenshots and recognized text. These can reveal anything on screen. The rest of the package excludes credentials, tokens, signed links, file contents, screenshots and clipboard text. |
| `settings.settings_window.paddle_covers` | PaddleOCR (%{pack}) covers English, Simplified Chinese, and Latin-script languages. Other languages chosen below (%{languages}) aren't covered; switch to Tesseract for other scripts. | PaddleOCR (%{pack}) covers English, Simplified Chinese, and Latin-script languages. Other languages chosen below (%{languages}) aren't covered. Switch to Tesseract for other scripts. |
| `settings.settings_window.paddleocr_pack_name_covers_english_2` | PaddleOCR (%{pack_name}) covers English, Simplified Chinese, and Latin-script languages. Your system language (%{uncovered_label}) isn't covered; switch to Tesseract for other scripts. | PaddleOCR (%{pack_name}) covers English, Simplified Chinese, and Latin-script languages. Your system language (%{uncovered_label}) isn't covered. Switch to Tesseract for other scripts. |
| `settings.settings_window.removed_elsewhere` | %{name} was removed elsewhere; your changes to it weren't saved. | %{name} was removed elsewhere. Your changes to it weren't saved. |
| `settings.settings_window.still_checking_the_upload_destination` | Still checking the upload destination; inspect until uploadTarget.checking is false. | Still checking the upload destination. Inspect until uploadTarget.checking is false. |
| `settings.shortcut_editor.shortcut_cannot_be_empty_use` | Shortcut cannot be empty; use clear to remove a hotkey. | Shortcut can't be empty. Use clear to remove a hotkey. |
| `settings.uguu_panel.uploads_go_to_your_own` | Uploads go to your own Uguu server, and anyone with a link can open the file. Uguu has no way for put.gd to delete a file: your server removes files when they expire, if it's set to, or you delete them on the server. | Anyone with the link can open a file on your Uguu server. put.gd can't delete it. Delete it on the server or set the server to expire files. |
| `storage.b2.backblaze_b2_cant_safely_replace` | Backblaze B2 can't safely replace an existing file. Change When a name exists in Settings → Save & share to Add a unique suffix or Skip duplicate names. | put.gd can't safely replace files by name on Backblaze B2. In Settings → Save & share, change When a name exists to Add a unique suffix or Skip duplicate names. |
| `storage.common.please_restart_sign_in_in` | Please restart sign-in in put.gd. | Start sign-in again in put.gd. |
| `storage.dav_provider.a_webdav_destination_has_no` | A WebDAV destination has no browser sign-in; store its user and password instead | A WebDAV destination has no browser sign-in. Store its user and password instead |
| `storage.dav_provider.replace_unsupported` | %{service} uploads can't replace an existing file. Change When a name exists in Settings → Save & share to Add a unique suffix or Skip duplicate names. | put.gd can't safely replace files by name on %{service}. In Settings → Save & share, change When a name exists to Add a unique suffix or Skip duplicate names. |
| `storage.dav_worker_main.plain_webdav_links_come_from` | Plain WebDAV links come from the link address; there is no share step | Plain WebDAV links come from the link address. There is no share step |
| `storage.dropbox_provider.dropbox_uploads_dont_overwrite_an` | Dropbox uploads don't overwrite an existing file by name. Change When a name exists in Settings → Save & share to Add a unique suffix or Skip duplicate names. | put.gd can't safely replace files by name on Dropbox. In Settings → Save & share, change When a name exists to Add a unique suffix or Skip duplicate names. |
| `storage.gcs_common.settings_bucket` | Invalid Google Cloud Storage settings: enter a valid bucket name (3–63 lowercase letters, digits, hyphens, or underscores; dotted domain names up to 222 characters). | Enter a Google Cloud Storage bucket name with 3–63 lowercase letters, digits, hyphens or underscores. Dotted domain names can have up to 222 characters. |
| `storage.gdrive_provider.google_drive_uploads_dont_overwrite` | Google Drive uploads don't overwrite an existing file by name. Change When a name exists in Settings → Save & share to Add a unique suffix or Skip duplicate names. | put.gd can't safely replace files by name on Google Drive. In Settings → Save & share, change When a name exists to Add a unique suffix or Skip duplicate names. |
| `storage.gdrive_provider.permanently_deletes_the_uploaded_file` | Permanently deletes the uploaded file from Google Drive (bypassing trash) after checking that its file ID, publication marker, content revision, and checksum still match. Google Drive has no atomic conditional delete, so a file replaced right after the check is still deleted. Its share link stops working. | Permanently deletes the file without using Trash. Checks the Google Drive file ID, publication marker, revision and checksum first. A replacement made just after the check will be deleted. The share link stops working. |
| `storage.http_common.file_cannot_be_used` | This file cannot be used. | This file can't be used. |
| `storage.http_common.settings_header_managed` | Invalid custom uploader settings: the header name %{name} cannot be set | Invalid custom uploader settings: the header name %{name} can't be set |
| `storage.http_common.sxcu_argument_placeholder` | The value of argument %{position} uses a placeholder put.gd cannot send or has invalid placeholder syntax. | The value of argument %{position} uses a placeholder put.gd can't send or has invalid placeholder syntax. |
| `storage.http_common.sxcu_deletion_url_repeats` | DeletionURL repeated the value of %{values} where put.gd cannot name it as a stored value, and was left out. | DeletionURL repeated the value of %{values} where put.gd can't name it as a stored value, and was left out. |
| `storage.http_common.sxcu_form_name_repeats` | FileFormName repeats the value of %{values}. It is kept in the configuration, so it cannot contain a credential. | FileFormName repeats the value of %{values}. It is kept in the configuration, so it can't contain a credential. |
| `storage.http_common.sxcu_header_placeholder` | The value of header %{position} uses a placeholder put.gd cannot send or has invalid placeholder syntax. | The value of header %{position} uses a placeholder put.gd can't send or has invalid placeholder syntax. |
| `storage.http_common.sxcu_key_moved` | Part of an address was taken for a key and is now stored as %{names}. If it is an album or a user ID that the server's links repeat, write it back into the address and remove it from Other secret values. | Part of the address was taken for a key and is now stored as %{names}. For a public album or user ID, put it back in the address and remove it from Other secret values. |
| `storage.http_common.sxcu_parameter_placeholder` | The value of parameter %{position} uses a placeholder put.gd cannot send or has invalid placeholder syntax. | The value of parameter %{position} uses a placeholder put.gd can't send or has invalid placeholder syntax. |
| `storage.http_common.sxcu_request_url_repeats` | RequestURL repeats the value of %{values} where put.gd cannot name it as a stored value (inside a placeholder, before the path, or across the query). Remove it from the file's RequestURL and send it as a header, parameter or argument. | RequestURL repeats the value of %{values} inside a placeholder, before the path or across the query. Remove it from RequestURL and send it as a header, parameter or argument. |
| `storage.http_common.sxcu_row_name_repeats` | The name of the %{label} repeats the value of %{values}. Names are kept in the configuration, so they cannot contain a credential. | The name of the %{label} repeats the value of %{values}. Names are kept in the configuration, so they can't contain a credential. |
| `storage.http_common.sxcu_url_repeats` | URL repeats the value of %{values}. put.gd saves and shares the link, so it can't contain a credential. Remove that value from URL, or set up the destination manually with Secret turned off if it isn't a credential (such as an album or user ID). | URL repeats the value of %{values}. Remove credentials from URL because put.gd saves and shares the link. For a public value like an album ID, set up the destination manually with Secret turned off. |
| `storage.http_provider.a_custom_uploader_cannot_check` | A custom uploader cannot check whether an upload was stored | A custom uploader can't check whether an upload was stored |
| `storage.http_provider.a_custom_uploader_cannot_look` | A custom uploader cannot look up a stored upload | A custom uploader can't look up a stored upload |
| `storage.http_provider.the_server_returned_a_deletion` | The server returned a deletion URL on another host than this destination's request URL. It would take a stored value of this destination there, so put.gd did not keep it and cannot delete this upload from the server. Delete it on the server itself. | The deletion URL would send a saved value to another host. put.gd discarded the URL. Delete the file on the server. |
| `storage.http_provider.the_server_returned_a_deletion_2` | The server returned a deletion URL that repeats a credential of this destination where put.gd cannot keep it by name, so it was not kept and put.gd cannot delete this upload from the server. Delete it on the server itself. | The deletion URL exposes a credential that put.gd can't replace with a reference. put.gd discarded the URL. Delete the file on the server. |
| `storage.http_provider.upload_came_back_without_a` | This upload came back without a deletion URL, so put.gd cannot delete it from the server. Delete it on the server itself. | This upload came back without a deletion URL, so put.gd can't delete it from the server. Delete it on the server itself. |
| `storage.http_template.input_in_response` | The placeholder %{token} cannot be used when reading the reply. | The placeholder %{token} can't be used when reading the reply. |
| `storage.http_template.the_placeholder_name_reads_the` | The placeholder {%{name}} reads the reply and cannot be used in the request. | The placeholder {%{name}} reads the reply and can't be used in the request. |
| `storage.http_worker_main.its_host_could_not_be` | its host could not be looked up | its host couldn't be looked up |
| `storage.http_worker_main.link_secret_body` | The server accepted the upload (HTTP %{status}), but the returned link contains a saved secret (%{label}), so put.gd didn't save or copy it. The file is likely on the server, and Retry upload would fail the same way. If that value isn't a credential, remove it from Body text. Otherwise, change what the server includes in links. | Upload accepted (HTTP %{status}). A secret (%{label}) blocked saving and copying the link. Retry upload resends the file. Have the server omit credentials from links. Re-enter Body text without the public value. Select Save to keychain or Use for this session. If the body contains no credentials, turn off Secret and re-enter it. |
| `storage.http_worker_main.link_secret_other` | The server accepted the upload (HTTP %{status}), but the returned link contains a saved secret (%{label}), so put.gd didn't save or copy it. The file is likely on the server, and Retry upload would fail the same way. If that value isn't a credential, write it into the address itself and remove it from Other secret values. Otherwise, change what the server includes in links. | Upload accepted (HTTP %{status}). A secret (%{label}) blocked saving and copying the link. Retry upload resends the file. Have the server omit credentials from links. Move public values from Other secret values into the address. |
| `storage.http_worker_main.link_secret_row` | The server accepted the upload (HTTP %{status}), but the returned link contains a saved secret (%{label}), so put.gd didn't save or copy it. The file is likely on the server, and Retry upload would fail the same way. If that value isn't a credential, turn off Secret on its row. Otherwise, change what the server includes in links. | Upload accepted (HTTP %{status}). A secret (%{label}) blocked saving and copying the link. Retry upload resends the file. Have the server omit credentials from links. For a public value, turn off Secret on its row and re-enter it. |
| `storage.http_worker_main.the_server_accepted_the_upload` | The server accepted the upload (HTTP %{status}), but compressed its reply (%{coding}), which put.gd doesn't unpack. The file may already be on the server, and Retry upload will send it again. Turn off response compression for this endpoint, or return the link in a response header. | Upload accepted (HTTP %{status}). put.gd can't unpack the reply (%{coding}). Retry upload sends the file again. Turn off response compression for this endpoint or return the link in a response header. |
| `storage.http_worker_main.the_server_answered_the_deletion_2` | The server answered the deletion request (HTTP %{status}), but the link still serves the file, so it wasn't deleted. The server may require confirmation on its own page or may be serving a cached copy. Select Retry deletion later, or delete it on the server. | The server replied (HTTP %{status}), but the link still works. The server may need confirmation or a cache may still hold the file. Select Retry deletion later or delete the file on the server. |
| `storage.http_worker_main.upload_came_back_without_a` | This upload came back without a deletion URL, so put.gd cannot delete it from the server. | This upload came back without a deletion URL, so put.gd can't delete it from the server. |
| `storage.http_worker_main.uploads_deletion_url_is_on` | This upload's deletion URL is on another host than its destination. put.gd does not send a stored value there, so it cannot delete this upload from the server. | The deletion URL points to another host. put.gd can't send a saved value there. Delete the file on the server. |
| `storage.imgur_worker_main.imgur_answered_the_upload_but` | Imgur answered the upload, but not with a link and delete key put.gd trusts. The image may be on Imgur; check imgur.com. | Imgur answered the upload, but not with a link and delete key put.gd trusts. The image may be on Imgur. Check imgur.com. |
| `storage.imgur_worker_main.imgurs_upload_page_didnt_offer` | Imgur's upload page didn't offer its file input. Imgur may have changed it; put.gd needs an update before it can upload there. | Imgur's upload page didn't offer its file input. Imgur may have changed it. put.gd needs an update before it can upload there. |
| `storage.imgur_worker_main.imgurs_upload_page_didnt_start` | Imgur's upload page didn't start the upload the way put.gd expects. Imgur may have changed it; put.gd needs an update before it can upload there. | Imgur's upload page didn't start the upload the way put.gd expects. Imgur may have changed it. put.gd needs an update before it can upload there. |
| `storage.proton_provider.proton_drive_cant_safely_replace` | Proton Drive can't safely replace an existing file. Change When a name exists in Settings → Save & share to Add a unique suffix or Skip duplicate names. | put.gd can't safely replace files by name on Proton Drive. In Settings → Save & share, change When a name exists to Add a unique suffix or Skip duplicate names. |
| `storage.sftp.sftp_uploads_cant_replace_an` | SFTP uploads can't replace an existing file. Change When a name exists in Settings → Save & share to Add a unique suffix or Skip duplicate names. | put.gd can't safely replace files by name on SFTP. In Settings → Save & share, change When a name exists to Add a unique suffix or Skip duplicate names. |
| `storage.sftp_client.the_file_changed_could_not` | The file changed or could not be read while it was uploading | The file changed or couldn't be read while it was uploading |
| `storage.sftp_provider.deletes_the_file_after_checking` | Deletes the file after checking that its size, modification time and owner are unchanged, and its contents for files up to 32 MB. SFTP has no atomic conditional delete, so a file replaced right after the check will still be deleted, and web caches may keep serving it. | Checks size, modification time and owner before deleting via SFTP. Also checks the contents of files up to 32 MB. A replacement made just after the check will be deleted. Web caches may still serve the file. |
| `storage.sftp_ssh.could_not_create_the_askpass` | could not create the askpass folder | couldn't create the askpass folder |
| `storage.sftp_ssh.could_not_open_the_askpass` | could not open the askpass socket | couldn't open the askpass socket |
| `storage.sftp_ssh.ssh_asked_a_keys_passphrase` | ssh asked for a key's passphrase, but two of your key files share the first 100 bytes of their path, which is all ssh shows, so put.gd didn't answer. Give one key a shorter path, or add it to your SSH agent. | Two key paths share the first 100 bytes, all ssh shows. put.gd couldn't tell which passphrase to send. Shorten one path or add the key to your SSH agent. |
| `storage.transport.could_not_connect_in_time` | could not connect in time | couldn't connect in time |
| `storage.transport.could_not_connect_within_the` | could not connect within the connect timeout | couldn't connect within the connect timeout |
| `storage.uguu_worker_main.test_redirect` | %{server} answered with a redirect (HTTP %{status}). put.gd doesn't follow redirects; enter the address uploads should go to. | %{server} answered with a redirect (HTTP %{status}). put.gd doesn't follow redirects. Enter the address uploads should go to. |
| `storage.uguu_worker_main.test_redirect_https` | %{server} answered with a redirect (HTTP %{status}) to https://. put.gd doesn't follow redirects; enter the address uploads should go to. | %{server} answered with a redirect (HTTP %{status}) to https://. put.gd doesn't follow redirects. Enter the address uploads should go to. |
| `storage.uguu_worker_main.your_uguu_server_at_server_6` | Your Uguu server at %{server} answered the upload with a redirect (HTTP %{status}). Check the server address in Destinations; it may need https:// or a different path. | Your Uguu server at %{server} answered the upload with a redirect (HTTP %{status}). Check the server address in Destinations. It may need https:// or a different path. |
| `tray.copy.holds_last` | Each link was copied as it finished; the clipboard has the last one. | Links copied as uploads finished. The clipboard holds the last link. |
| `ui.main.allocation_policy_failed` | Could not apply the editor allocation policy | Couldn't apply the editor allocation policy |
| `ui.main_window.put_images_into_one_album` | Put images into one album with one link. Open its menu to add images from this computer; images dropped here are added too. Nothing is shared until you select Share. | Create one link for an album. Add images from the menu or drop them here. Select Share album to upload. |
| `ui.main_window.select_a_screen_region_to` | Select a screen region to redact, blur, crop, or annotate before uploading. Open its menu for Capture scrolling region & edit, or to edit an existing image; a PNG or JPEG dropped here opens too. | Select a region to edit before uploading. Use the menu for Capture scrolling region & edit or an existing image. You can also drop a PNG or JPEG here. |
| `ui.page_composer.captions_lost` | The caption for %{names} couldn't be kept; that item was removed. / The captions for %{names} couldn't be kept; those items were removed. | Removed %{names} because its caption couldn't be kept. / Removed %{names} because their captions couldn't be kept. |
| `ui.ui_application_controller.hotkeys_could_not_be_paused` | Hotkeys could not be paused. Try recording again. | Hotkeys couldn't be paused. Try recording again. |
| `history.window.left_out_reason` | — | %{item}. |
| `settings.diagnostics_state.accepted` | — | Queued |
| `settings.diagnostics_state.acquiring` | — | Capturing |
| `settings.diagnostics_state.cancelled` | — | Cancelled |
| `settings.diagnostics_state.completed` | — | Completed |
| `settings.diagnostics_state.editing` | — | Editing |
| `settings.diagnostics_state.failed` | — | Failed |
| `settings.diagnostics_state.interrupted` | — | Interrupted |
| `settings.diagnostics_state.partial` | — | Finished with errors |
| `settings.diagnostics_state.recognizing` | — | Reading text |
| `settings.diagnostics_state.recording` | — | Recording |
| `settings.diagnostics_state.running` | — | In progress |
| `settings.diagnostics_state.stored` | — | Saved |
| `settings.diagnostics_state.unknown` | — | Status unknown |
| `storage.brand.proton_drive` | — | Proton Drive |
| `storage.brand.sftp` | — | SFTP |
