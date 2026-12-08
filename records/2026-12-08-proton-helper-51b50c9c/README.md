# Proton helper 51b50c9c P6: desktop acceptance passed

All three physical desktop functional runs passed (m74 27/27, f44 23/23, k72 27/27) on PR #2459 CI run 48168289282 test-merge packages. The receipts distinguish the producer head from the tested merge and record both parents.

All three hosts obtained two clean post-use idle windows and passed 4/4 active measurements. Earlier Fedora attempts were blocked by external test/build contention and remain retained; the final authorized p10f8/p10f9 run passed. This is helper-specific P6 evidence, not stable-release acceptance. No gate was changed.

The installer audit passed all seven packages on d69 using an archive of tested head 367a73c49. Every package carries helper SHA-256 51b50c9c8f4a6edc6952ba697ba44a449024a7ff3b09d0386d6b2b67b0acf09c, Bun 1.4.5 and SDK js@0.25.0.

See p6-facts.md for measurements, exact host/package identities, findings, retained files and hashes, first attempts, cleanup and limitations. The separately delivered JSON receipts bind this record’s published commit, following the previous P6 record layout. Numeric archives exclude private profiles, credentials, account details, share links and payloads. History PNGs were individually inspected. The extra post-upload observation was canceled before it ran on any host.

The additional pre-quiet check and cancellation accounting are in drivers/. first-attempt-drivers/ preserves the initially adapted driver with its inherited cancellation lifetime mistake. All failed attempts and rejected windows stay in the numeric archives. Orchestration footer errors and the successful workstation-side verified-clean quiet releases are recorded in the facts. Archived per-host scripts retain what was actually staged.
