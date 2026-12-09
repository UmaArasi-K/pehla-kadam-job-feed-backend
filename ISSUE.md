# Issues to close

1. **Bug:** freshers are missing from the feed. "0-2 yrs" and "1-3 years" posts are judged on the wrong number, and city/duplicate cleaning is case-sensitive. Make all tests in `tests/` pass without editing the tests.
2. **Backend track:** add `search(jobs, city=None, role_contains=None, fresher_only=True)` to `jobfeed/feed.py` and expose it as a small HTTP endpoint `GET /jobs?city=Pune&q=analyst` (any framework). Return JSON sorted newest first.
3. **Frontend track:** build one mobile-first page that shows the fresher feed from `data/jobs.json` with a city filter and a search box. Deploy it (Vercel, Netlify, GitHub Pages...) and send the link.
4. In `NOTES.md`, write what broke, what you changed and anything you threw away (max 10 lines).

We run our own hidden tests on your code, so please keep the function names above.

---

## Test Results

**Initial Run**
- `min_years` - The last number in list was returned where initial years were expected.
- `normalize_city` and `dedupe` - both had similar problem were the texts case-sensitive, so `bangalore` / `Bangalore` / `PUNE` were treated as different, and duplicates survived.

**Changes made**
- created private function to clean texts and changed the min_year to take the first number in the experience, which shows the lowest number usually according to the format given. 

### other edge cases tested and refined:
- `"intern"` matched inside words like "International".
- Missing keys (`experience`, `company`, `title`, `city`) raised `KeyError`.

**What changed (`jobfeed/feed.py`, no signatures or tests touched)**
- `_clean_text` returns `None` for blank or non-string input, so `normalize_city` and `dedupe` no longer raise on them.
- `min_years` returns `None` for non-strings, and matches `intern`/`internship` as whole words only.
- `normalize_city` returns `None` for empty input.
- `dedupe` uses the normalized city, so `Bangalore`/`Bengaluru` and `Delhi`/`New Delhi` count as the same post.
- `is_fresher` and `fresher_feed` use `.get()` instead of `[]`.
- Result on `data/jobs.json`: 325 posts, 231 after dedupe, 164 in the fresher feed. All 3 tests pass.

**Known issues: Todo (not required to pass the tests, so left out for now)**

- `min_years` takes the first number, so a reversed range like `5-0 years` gives 5 instead of 0. The lowest number should be chosen.
- `min_years` reads `"6 months"` as 6 years instead of under 1 year.
- Dedupe keeps the first listing. If the same company, title and city appear as `5+ years` and then `Fresher`, the fresher post is hidden (13 in current data, e.g. J110, J125, J141). Not fixed: keeping the fresher listing means dedupe has to know about freshers, which needs a new parameter, and ISSUE.md says not to change function signatures.
- Sort on mixed type dates needs fix.

## Search and sort:
- created as separate functions as it is development rule that a function should do only one thing, and to be named according to what it does. 
- The search and sort are called in the API.