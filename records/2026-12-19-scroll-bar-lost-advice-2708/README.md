# Scrolling capture bar while the page is lost (#2708)

This record shows the scrolling capture bar while the page is lost, before and after the change on branch fix/2708-lost-bar-advice (head ded36f772, on nightly 2e3b4846b).

- `scroll-bar-lost-before-after.png` holds four renders from `putgd-ui-catalog`, made offscreen on aurora-amd with the dark theme, catalog part `review`. The first panel is nightly 2e3b4846b's `scroll-bar-lost`. The other three come from the branch: `scroll-bar-lost`, `scroll-bar-lost-fractional` and `scroll-bar-lost-auto-gave-up-fractional`. Red boxes mark what changed.
- Before: when put.gd loses the page, the bar says "Scroll back a little" at any scale, and the Auto-scroll button looks live even though the session ignores it while lost.
- After: at 100% the bar still says "Scroll back a little", because scrolling back finds the page there. At a fractional scale scrolling back never finds it, so the bar says "Select Done to keep the image". At every scale the Auto-scroll button is turned off while the page is lost, and it comes back on when put.gd finds the page again.
- The branch's tests passed on aurora-amd: test_review_window_actions (46 cases, including scrollBarLostAdviceMatchesWhatCanRecover), test_scroll_fractional (including the new testLostByHand) and test_scroll_tracker.
