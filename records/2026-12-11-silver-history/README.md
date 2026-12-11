# Silver layout and History views

[Source 651c0a2b93f3c01e7bd9c5d7ed81711518226aa4](https://github.com/patrick-hudson/put.gd-desktop/commit/651c0a2b93f3c01e7bd9c5d7ed81711518226aa4), tree `92812babd30717dad1f9a659514651b37c9e934a`. Built with the CMake dev preset and distro Qt 6.10.2. The [build checksums](binaries.txt) identify the desktop test executable and production binaries separately.

The images below are unedited 1920 × 1080 Spectacle captures from physical Kubuntu 26.04 running Plasma 6.6.6 on Wayland. The Qt Widgets fixture linked the application libraries and used a solid desktop backdrop, an isolated History, synthetic captures, a draft album and a test destination. Silver was enabled explicitly. The [earlier default layout](https://github.com/patrick-hudson/put.gd-evidence/blob/8fde98b4ae220419b912515695a55be7180c73f8/records/2026-12-08-history-counts-no-file-rows/frames/8-history-counts.png) was recorded on Aurora Plasma with a different dataset and build.

The run passed. The History controls stayed at the same vertical position through List, Gallery and Filmstrip. Escape restored focus from the themed viewers. The test retried a failed upload and checked that the old status cleared. Separate production process tests exercised startup preferences, and the offscreen GUI suite passed in both layouts. This is scoped UI evidence. It does not establish cloud service or release acceptance.

List is the first History view. The fixture selects the first item to show its inspector. Delete fits below the receipt without scrolling.

![List is the first History view](list.png)

Enable Silver UI lives in Advanced. The helper line explains the restart. The menu arrows sit with their own commands.

![Enable Silver UI lives in Advanced](advanced.png)

Filmstrip keeps the filters and view controls in place. The encrypted link warning sits directly above Copy link.

![Filmstrip keeps the filters and view controls in place](dark.png)

Light Filmstrip keeps the lock and sharing consequence visible on a pale panel.

![Light Filmstrip keeps the lock and sharing consequence visible on a pale panel.](light.png)

Gallery trades the list for thumbnails without moving the search field or view buttons.

![Gallery trades the list for thumbnails without moving the search field or view buttons.](gallery.png)

General uses appearance cards to preview the desktop, dark and light schemes.

![General uses appearance cards to preview the desktop, dark and light schemes.](settings.png)

The empty page offers storage setup and local copies together.

![The empty page offers storage setup and local copies together.](destinations.png)

The configured example shows the bucket and folder for a synthetic S3 profile. No provider request was made.

![The configured example shows the bucket and folder for a synthetic S3 profile](configured-light.png)

The separate Preview window uses one title and the same dark frame as History.

![The separate Preview window uses one title and the same dark frame as History.](standalone.png)

The technical receipt uses the same frame with insets around the JSON and copy action. The fixture dismisses the confirmation without deleting anything.

![The technical receipt uses the same frame with insets around the JSON and copy action](receipt.png)

At minimum width the command bar retains direct actions with fewer labels.

![At minimum width the command bar retains direct actions with fewer labels.](minimum.png)

At 150% text and minimum width, the action row moves below navigation. Copy link and Details remain available.

![At 150% text and minimum width, the action row moves below navigation](text150-small.png)

A dismissible confirmation floats at bottom center. No rows move when it appears.

![A dismissible confirmation floats at bottom center](copied.png)
