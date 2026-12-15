# Silver as the default layout

[Desktop PR #2603](https://github.com/patrick-hudson/put.gd-desktop/pull/2603) changes the layout used when no choice was saved. The standard layout remains available in Settings → Advanced.

## Builds and method

The baseline ran from the extracted Ubuntu 24.04 DEB for 26.1215.8676-nightly (5f3e7e12b11ead8c07e935feaeb06d2f5dbc48a7, package SHA-256 6d3e6f56b2962cab093feb31d76c036bdb0d0fa48e2788e4dbd833ee3c60366d). The candidate used the dev preset with debug symbols disabled, Qt from each distribution and the verified AWS SDK 1.11.949. The source was 7dfc345dc354158d65d86b2884a5068156f557b9, tree 2e84dc504cd92377775e6e8150b2900606d5aa15. The last change since b3ef33ae6 touched only the catalog fixture. The resident, UI and CLI binaries were unchanged. Source checksums matched on both hosts.

| Physical desktop | Resident SHA-256 | UI SHA-256 |
|---|---|---|
| Mint 22.3 Cinnamon 6.6.9 X11 (m74) | 0d199181dcd9bf89d94165750d17632970da79c714d07721bdfde14262c8e6a8 | 054365f520490c17d9a74f518f19ee115d83778f0a45b36b7ff9d24441b96573 |
| Kubuntu 26.04.1 Plasma 6.6.6 Wayland (k72) | 5f51eaeca136b442720dc850e0671e6f24d8d58f0015604011a5f62db69aaca8 | 08f60019be1628040369b3f036d1d0ccd7170e2eec4e2a52497000da10120999 |

Each test used private XDG directories and a new resident for each launch. We checked the saved key with settings.get, inspected the Advanced checkbox and the Silver-only main capture control through ui.settingsPage, and verified the rendered layouts on the physical desktop. We used settings.patch with the observed revision for changes between launches. The running window kept its layout after each save. Session sockets were 70 UTF-8 bytes. No uploads or user configuration were involved.

## Results

| Launch | Saved key | Override | Active layout | Checkbox |
|---|---|---|---|---|
| First launch | absent | unset | Silver | on |
| After saving an unrelated preference | absent | unset | Silver | on |
| Force Silver | false | 1 | Silver | off |
| Restart after removing override | false | unset | Standard | off |
| Force standard | true | 0 | Standard | on |
| Restart after removing override | true | unset | Silver | on |

On Cinnamon, real pointer clicks on the switch saved false, true and false in one window. The last change took effect on restart. The baseline started in standard with the switch off. Pictures show the full 1920 × 1080 desktop on a plain test backdrop, with the desktop panel covered by the build footer and an outline added to the setting.

- [Before](before-advanced.png)
- [After](first-advanced.png)
- [After switching off, before restarting](optout.png)

The initial implementation missed the S3 shared-header contract and omitted an explicit true on the second save. The corrected build passed the header contract and the Settings round trip in both layouts. The catalog needed its own Silver header after that dependency was removed. These checks cover the layout change only. They do not establish release acceptance.
