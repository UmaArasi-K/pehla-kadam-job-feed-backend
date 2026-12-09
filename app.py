from fastapi import FastAPI
from jobfeed.feed import load, search, sort_jobs

app = FastAPI()


@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = None):
    return sort_jobs(search(load(), city=city, role_contains=q))
