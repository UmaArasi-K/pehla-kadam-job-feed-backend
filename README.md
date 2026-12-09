# job-feed-starter (practice repo for a hiring task)

**Given:
**
A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

**Solved:**
Failed tests all pass now. The search, sort functions added. As well as an API endpoint for listing jobs with search and sort added.

**Known Issues [TODO]:
**

- 5-0 years gives 5 instead of 0.
- 6 months is read as 6 years.
- dedupe keeps the first listing, so a Fresher post can be hidden by a 5+ years duplicate. Fixing it needs a new parameter.
- sort fails on mixed-type dates.
- removed title tie-break in `sort` as it was mentioned to sort only on date.
