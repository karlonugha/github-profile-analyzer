"""
Visualizer — generates charts and saves them as PNG files.
"""

import os
import matplotlib
matplotlib.use("Agg")  # non-interactive backend for file output
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd

OUTPUT_DIR = "output"


def _ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def plot_language_breakdown(language_series: pd.Series) -> str:
    """Pie chart of language distribution. Returns saved file path."""
    _ensure_output_dir()
    if language_series.empty:
        return ""

    # Keep top 7, group the rest as "Other"
    top = language_series.head(7)
    other_count = language_series.iloc[7:].sum()
    if other_count > 0:
        top["Other"] = other_count

    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, texts, autotexts = ax.pie(
        top.values,
        labels=top.index,
        autopct="%1.1f%%",
        startangle=140,
        pctdistance=0.82,
    )
    for text in autotexts:
        text.set_fontsize(9)
    ax.set_title("Language Breakdown", fontsize=14, fontweight="bold", pad=20)
    plt.tight_layout()

    path = os.path.join(OUTPUT_DIR, "language_breakdown.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    return path


def plot_top_repos(top_repos_df: pd.DataFrame) -> str:
    """Horizontal bar chart of top repos by stars. Returns saved file path."""
    _ensure_output_dir()
    if top_repos_df.empty:
        return ""

    fig, ax = plt.subplots(figsize=(9, 5))
    colors = ["#2ea44f" if s > 0 else "#d0d7de" for s in top_repos_df["stars"]]
    bars = ax.barh(top_repos_df["name"], top_repos_df["stars"], color=colors)

    ax.set_xlabel("Stars", fontsize=11)
    ax.set_title("Top Repositories by Stars", fontsize=14, fontweight="bold")
    ax.invert_yaxis()

    for bar, val in zip(bars, top_repos_df["stars"]):
        ax.text(
            bar.get_width() + 0.1,
            bar.get_y() + bar.get_height() / 2,
            str(val),
            va="center",
            fontsize=9,
        )

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "top_repos.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    return path


def plot_commit_trend(commit_df: pd.DataFrame) -> str:
    """Line chart of weekly commit activity. Returns saved file path."""
    _ensure_output_dir()
    if commit_df.empty:
        return ""

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.fill_between(commit_df["week"], commit_df["commits"], alpha=0.3, color="#0969da")
    ax.plot(commit_df["week"], commit_df["commits"], color="#0969da", linewidth=1.5)
    ax.set_xlabel("Week", fontsize=11)
    ax.set_ylabel("Commits", fontsize=11)
    ax.set_title("Commit Activity (Last 52 Weeks)", fontsize=14, fontweight="bold")
    plt.xticks(rotation=30, ha="right", fontsize=8)
    plt.tight_layout()

    path = os.path.join(OUTPUT_DIR, "commit_trend.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    return path
