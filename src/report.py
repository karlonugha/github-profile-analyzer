"""
Report generator — renders an HTML report from analysis results.
"""

import os
from datetime import datetime
from jinja2 import Environment, FileSystemLoader

TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "..", "templates")
OUTPUT_DIR = "output"


def generate_html_report(
    user: dict,
    stats: dict,
    top_repos,
    language_chart: str,
    top_repos_chart: str,
    commit_chart: str,
) -> str:
    """Render the HTML report and save it to output/report.html."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
    template = env.get_template("report.html")

    # Convert chart paths to relative paths for the HTML file
    def to_relative(path: str) -> str:
        if not path:
            return ""
        return os.path.basename(path)

    html = template.render(
        user=user,
        stats=stats,
        top_repos=top_repos.to_dict(orient="records") if not top_repos.empty else [],
        language_chart=to_relative(language_chart),
        top_repos_chart=to_relative(top_repos_chart),
        commit_chart=to_relative(commit_chart),
        generated_at=datetime.now().strftime("%B %d, %Y at %H:%M"),
    )

    output_path = os.path.join(OUTPUT_DIR, "report.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    return output_path
