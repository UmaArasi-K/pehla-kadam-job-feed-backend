# job-feed-starter (practice repo for a hiring task)

**Given:**
A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

**Solved:**
Failed tests all pass now. The search, sort functions added. As well as an API endpoint for listing jobs with search and sort added.

**Known Issues [TODO]:**

- 5-0 years gives 5 instead of 0.
- 6 months is read as 6 years.
- dedupe keeps the first listing, so a Fresher post can be hidden by a 5+ years duplicate. Fixing it needs a new parameter.
- sort fails on mixed-type dates.
- removed title tie-break in `sort` as it was mentioned to sort only on date.

## To be changed: `load` path

`load()` reads `data/jobs.json` relative to the folder the app is started from. `app.py` just calls `load()`, so the API must be started from the project root, which `uvicorn app:app` needs anyway. A single fix inside `jobfeed/feed.py` would cover every caller (API, tests, scripts):

```python
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


def load(path=DATA_FILE):
    with open(path) as f:
        return json.load(f)
```

`app.py` would not need to change.

Not done yet: it changes the default value of `path`, and the task says not to change signatures.

Optional: choose the file with an environment variable, falling back to the same path:

```python
import os

DATA_FILE = Path(os.environ.get("JOBS_FILE", Path(__file__).parent / "data" / "jobs.json"))
```

Then run with `JOBS_FILE=/some/other/jobs.json uvicorn app:app`. Render also lets you set it under Environment.

Link to API: https://pehla-kadam-job-feed-backend.onrender.com/jobs
