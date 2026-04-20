"""
Analyzer — processes raw GitHub data into structured insights.
"""

from collections import Counter
import pandas as pd


def get_language_breakdown(repos: list[dict]) -> pd.Series:
    """Count repos per language, excluding None."""
    languages = [r["language"] for r in repos if r.get("language")]
    counts = Counter(languages)
    return pd.Series(counts).sort_values(ascending=False)


def get_top_repos(repos: list[dict], n: int = 5) -> pd.DataFrame:
    """Return top N repos sorted by stars."""
    data = [
        {
            "name": r["name"],
            "stars": r["stargazers_count"],
            "forks": r["forks_count"],
            "language": r.get("language") or "N/A",
            "description": r.get("description") or "",
            "url": r["html_url"],
        }
        for r in repos
    ]
    df = pd.DataFrame(data)
    return df.sort_values("stars", ascending=False).head(n).reset_index(drop=True)


def get_repo_stats(repos: list[dict]) -> dict:
    """Compute aggregate stats across all repos."""
    total_stars = sum(r["stargazers_count"] for r in repos)
    total_forks = sum(r["forks_count"] for r in repos)
    total_watchers = sum(r["watchers_count"] for r in repos)
    forked = sum(1 for r in repos if r.get("fork"))
    original = len(repos) - forked

    return {
        "total_repos": len(repos),
        "original_repos": original,
        "forked_repos": forked,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "total_watchers": total_watchers,
    }


def get_commit_trend(activity: list[dict]) -> pd.DataFrame:
    """Convert weekly commit activity into a DataFrame."""
    if not activity:
        return pd.DataFrame(columns=["week", "commits"])
    rows = [{"week": w["week"], "commits": w["total"]} for w in activity]
    df = pd.DataFrame(rows)
    df["week"] = pd.to_datetime(df["week"], unit="s")
    return df
