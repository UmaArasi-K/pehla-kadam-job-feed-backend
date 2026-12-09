**What broke:** `min_years` judged ranges like `0-2 yrs` on the wrong number, and city/duplicate cleaning was case-sensitive.
**What changed (`feed.py`, no signatures or tests touched):**
- Added private `_clean_text` (lowercase, trim, `None` for blank/non-string). `normalize_city` and `dedupe` use it, and `dedupe` uses the normalized city.
- `min_years` takes the first number and matches `intern` as a whole word only. `.get()` replaces `[]` for missing keys.
- `search` and `sort_jobs` are separate functions, as a function should do one thing and be named for it. The API calls `sort_jobs(search(...))`.
- Result: 325 posts, 231 after dedupe, 164 in the fresher feed. All 3 tests pass.
**Dropped:** title tie-break in `sort_jobs`, and sorting inside `search`.
**To change later:** move the `data/jobs.json` path into `load`'s default, built from `__file__`, so it works from any folder. Not done now because it changes a signature. `app.py` calls `load()` as is, so start it from the project root (`uvicorn app:app` needs that anyway). Code is in `README.md`.
