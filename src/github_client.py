"""
GitHub API client — handles all requests to the GitHub REST API.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.github.com"


def _get_headers() -> dict:
    token = os.getenv("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def get_user(username: str) -> dict:
    """Fetch public profile data for a GitHub user."""
    response = requests.get(f"{BASE_URL}/users/{username}", headers=_get_headers())
    response.raise_for_status()
    return response.json()


def get_repos(username: str) -> list[dict]:
    """Fetch all public repositories for a user (handles pagination)."""
    repos = []
    page = 1
    while True:
        response = requests.get(
            f"{BASE_URL}/users/{username}/repos",
            headers=_get_headers(),
            params={"per_page": 100, "page": page, "type": "owner"},
        )
        response.raise_for_status()
        batch = response.json()
        if not batch:
            break
        repos.extend(batch)
        page += 1
    return repos


def get_commit_activity(username: str, repo_name: str) -> list[dict]:
    """Fetch weekly commit activity for a repo (last 52 weeks)."""
    response = requests.get(
        f"{BASE_URL}/repos/{username}/{repo_name}/stats/commit_activity",
        headers=_get_headers(),
    )
    if response.status_code == 202:
        # GitHub is computing stats, return empty for now
        return []
    if response.status_code != 200:
        return []
    return response.json()
