"""
GitHub Profile Analyzer
-----------------------
Usage:
    py main.py <github_username>

Example:
    py main.py torvalds
"""

import sys
import os
from src.github_client import get_user, get_repos, get_commit_activity
from src.analyzer import (
    get_language_breakdown,
    get_top_repos,
    get_repo_stats,
    get_commit_trend,
)
from src.visualizer import plot_language_breakdown, plot_top_repos, plot_commit_trend
from src.report import generate_html_report


def main():
    if len(sys.argv) < 2:
        print("Usage: py main.py <github_username>")
        sys.exit(1)

    username = sys.argv[1]
    print(f"\n🔍 Analyzing GitHub profile: {username}\n")

    # --- Fetch data ---
    print("  Fetching user profile...")
    try:
        user = get_user(username)
    except Exception as e:
        print(f"  ✗ Could not fetch user '{username}': {e}")
        sys.exit(1)

    print("  Fetching repositories...")
    repos = get_repos(username)
    print(f"  Found {len(repos)} repositories.")

    # Fetch commit activity for the most starred repo
    commit_df = None
    if repos:
        top_repo = max(repos, key=lambda r: r["stargazers_count"])
        print(f"  Fetching commit activity for '{top_repo['name']}'...")
        activity = get_commit_activity(username, top_repo["name"])
        commit_df = get_commit_trend(activity)

    # --- Analyze ---
    print("\n  Analyzing data...")
    stats = get_repo_stats(repos)
    language_series = get_language_breakdown(repos)
    top_repos_df = get_top_repos(repos, n=10)

    # --- Visualize ---
    print("  Generating charts...")
    lang_chart = plot_language_breakdown(language_series)
    repos_chart = plot_top_repos(top_repos_df)
    commit_chart = plot_commit_trend(commit_df) if commit_df is not None else ""

    # --- Report ---
    print("  Building HTML report...")
    report_path = generate_html_report(
        user=user,
        stats=stats,
        top_repos=top_repos_df,
        language_chart=lang_chart,
        top_repos_chart=repos_chart,
        commit_chart=commit_chart,
    )

    print(f"\n✅ Report generated: {os.path.abspath(report_path)}")
    print("   Open output/report.html in your browser to view it.\n")


if __name__ == "__main__":
    main()
