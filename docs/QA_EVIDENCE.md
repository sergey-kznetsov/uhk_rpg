# QA evidence — Фарлум 2.0

## 2026-12-02 / S01-S-006

Base: 3667b830fe631dde075649b7ac3c980bd13df48e.

PASS (JS assertions in connector session, documentation only): 634 unique IDs, 635 CSV lines including header, exactly one changed row, six ARCH_REVIEWED rows, S01-S-007 remains NEEDS_MANUAL_REVIEW, state JSON parsed. Planned acceptance cases in S01_REVIEW_002.md; no runtime tests executed. Foundry E2E NOT_RUN: no live instance available; S01 is documentation, not runtime. No world or vendor changes.

## 2026-12-02 — governance handoff and two-pass S01 control

Commit `f08a6304db9ecf0671d8bad99c70164b23b5bf5a`. [GitHub Actions #46740527820](https://github.com/sergey-kznetsov/uhk_rpg/actions/runs/46740527820): **SUCCESS**. `python3 scripts/validate_checkpoint.py`: PASS, `S01 / ARCHITECTURE`, 6/634 architecture reviews, 0/634 semantic reviews, next `S01-S-007`, Foundry E2E `NOT_RUN`; workflow clean-worktree check PASS. `python3 -m unittest discover -s tests -p test_checkpoint.py -v`: **10/10 tests PASS**, including checks for stage jumps, wrong next ID, non-sequential reviews, false Foundry E2E, prohibited ledger regeneration, premature semantic/S01 completion. This is governance/integrity QA only, not a game-runtime test.

The source-file order and `S01-S-006` audit are unchanged; no game code, assets, worlds or imported D&D vendor modules changed. Do not equate 6 architecture rows with completed HK implementation.
