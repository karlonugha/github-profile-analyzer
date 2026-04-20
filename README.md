# GitHub Profile Analyzer

A Python tool that fetches data from the GitHub API and generates a visual HTML report for any public GitHub profile.

## Features

- Profile overview (bio, followers, following)
- Language breakdown pie chart
- Top repositories bar chart
- Commit activity trend line chart
- Clean dark-themed HTML report

## Setup

1. **Clone and enter the project**
   ```bash
   cd github-profile-analyzer
   ```

2. **Create a virtual environment**
   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your GitHub token** (optional but recommended to avoid rate limits)
   - Copy `.env.example` to `.env`
   - Create a token at https://github.com/settings/tokens (no scopes needed for public data)
   - Paste it in `.env`

## Usage

```bash
py main.py <github_username>
```

**Examples:**
```bash
py main.py torvalds
py main.py gvanrossum
py main.py your-username
```

The report is saved to `output/report.html`. Open it in your browser.

## Project Structure

```
github-profile-analyzer/
├── main.py               # Entry point
├── requirements.txt
├── .env.example
├── src/
│   ├── github_client.py  # GitHub API requests
│   ├── analyzer.py       # Data processing with pandas
│   ├── visualizer.py     # Chart generation with matplotlib
│   └── report.py         # HTML report rendering with Jinja2
├── templates/
│   └── report.html       # Jinja2 HTML template
└── output/               # Generated charts and report (git-ignored)
```

## Tech Stack

- **requests** — GitHub API calls
- **pandas** — data processing
- **matplotlib** — chart generation
- **jinja2** — HTML templating
- **python-dotenv** — environment variable management
