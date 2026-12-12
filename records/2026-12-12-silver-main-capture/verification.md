# Rebuild and verification

At 43dfc487cd3bf1e301fb171d61704a2ef40b2e19 on k72, the first GUI test
expected the literal region key. It now checks the effective value because
returning to the default can omit the key. Both GUI runs passed.

A first incremental resident build aborted during MCP inspection. Source
transfer had preserved timestamps while warming build prerequisites. The
Ninja dependency inventory identified four objects still built with old
inputs. Recompiled ViewState, LogService, VersionCountService and
FalseAlarmReports and relinked the resident, CLI, tests and Qt fixture.
The production code did not change. Repeated both GUI runs, settings and all
six MCP integration tests, including the Silver preference through stdio,
the CLI and a private resident. All passed. No production uploads were made.

The second native Wayland run on the relinked fixture reproduced every
published PNG byte for byte. Same host, synthetic profile, layout and
limitations as the first run. The desktop and build leases were released.

| Binary | SHA-256 after relinking |
| --- | --- |
| Qt fixture | 197ad7388aa9f26b5bd6f864407407f180643a8c3f4a34e13dfca5156c604026 |
| test_gui_application | 747369e9e830cef4af9f7d5439622bd637d8f372f7e16ec605c46262469eefee |
| test_settings | aeb7abe9a5b349979fb0b7efba7599d1449270f2e7a0a7ec3a5289524defe7c1 |
| putgd | 908e07eb94f3613b66efe039d6bb6b25697352c3e184153150edfcab1b32e94c |
| putgd-cli | bb80a1a906aff82f2807975e21945f0ee2667a82875d7defdece70a817269ccd |
