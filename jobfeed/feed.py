"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def _clean_text(s):
    if not isinstance(s, str):
        return None
    return " ".join(s.lower().split()) or None


def normalize_city(city):
    c = _clean_text(city)
    if not c:
        return None
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not isinstance(experience, str):
        return None
    e = experience.lower()
    if "fresher" in e or re.search(r"\bintern(ship)?s?\b", e):
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience"))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            _clean_text(j.get("company")),
            _clean_text(j.get("title")),
            normalize_city(j.get("city")),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j.get("city")))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    chosen_city = normalize_city(city)
    chosen_role = _clean_text(role_contains)
    jobs = jobs or []
    if fresher_only:
        retrieved_jobs = fresher_feed(jobs)
    else:
        retrieved_jobs = [
            dict(j, city=normalize_city(j.get("city")))
            for j in dedupe(jobs)
        ]
    return [
        job for job in retrieved_jobs
        if (chosen_city is None or job.get("city") == chosen_city)
        and (
            chosen_role is None
            or chosen_role in (_clean_text(job.get("title")) or "")
        )
    ]


def sort_jobs(jobs, descending=True):
    return sorted(
        jobs or [],
        key=lambda e: (e.get("posted_on") or ""),
        reverse=descending,
    )
