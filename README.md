# Resume Website

A clean, responsive static resume website for Andrea Kaplen built with HTML5, Bootstrap v5, vanilla JavaScript, and CSS. The site is hosted on GitHub Pages and includes dynamic course rendering and print-to-PDF functionality.

## Project description

A lightweight, static resume site built with semantic HTML5, Bootstrap v5 components, and vanilla JavaScript. The site dynamically renders completed Pluralsight courses from JSON data, includes responsive design, professional styling, and a print stylesheet for PDF export. Key features:
- Responsive navigation and layout with Bootstrap v5
- Completed courses grouped by topic, from [data/courses.json](site/data/courses.json)
- Resume content written into [site/index.html](site/index.html) from [data/resume.json](site/data/resume.json)
- Print-friendly styles for exporting as PDF
- Readable without JavaScript, apart from the course list
- Deployment to GitHub Pages with a manually run GitHub Actions workflow

## Project structure

```
├── README.md                           — this file
├── schemas/
│   ├── courses.schema.json             — shape of the course data (generated)
│   └── resume.schema.json              — shape of the resume data (generated)
├── scripts/
│   ├── render_resume.py                — writes the resume data into index.html
│   ├── check_site.py                   — checks run before every deploy
│   └── requirements-check.txt          — pinned packages for that check
├── site/                               — deployed site folder
│   ├── .nojekyll                       — disable Jekyll processing for GitHub Pages
│   ├── index.html                      — main resume page
│   ├── favicon.svg                     — browser tab icon
│   ├── data/
│   │   ├── courses.json                — completed courses by topic (generated)
│   │   └── resume.json                 — resume content (generated)
│   ├── scripts/
│   │   └── index.js                    — DOM helpers and course rendering
│   └── styles/
│       ├── style.css                   — site styles
│       └── print.css                   — print and PDF styles
├── .github/
│   ├── copilot-instructions.md         — Copilot build guidelines
│   └── workflows/
│       └── deploy.yml                  — GitHub Pages deployment workflow
└── .vscode/                            — VS Code workspace settings
```

## Deployment

Deployment is manual: pushing to the repository does not publish the site. To publish, run the **Deploy static content to Pages** workflow on the `master` branch, from the Actions tab or with:

```sh
gh workflow run deploy.yml --ref master
```

The workflow:
1. Checks out the code
2. Checks the site, and stops if a data file does not match its schema, a topic id is used twice, a
   file under `site/` looks like it holds an email address or phone number, or `index.html` does not
   match `resume.json`
3. Configures GitHub Pages
4. Uploads only the `site/` folder as a GitHub Pages artifact
5. Deploys the artifact to GitHub Pages

To run the same check locally:

```sh
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements-check.txt
.venv/bin/python scripts/check_site.py
python3 scripts/render_resume.py --check
```

**Live site**: <https://andreak3779.github.io/Resume_Site/>

## How to view

### Online
- Visit the live GitHub Pages site: <https://andreak3779.github.io/Resume_Site/>

### Locally
Run a local static server from the project root. Opening the file directly does not load the course
list.

```sh
python3 -m http.server 8000
# then open http://localhost:8000/site/
```

## Technologies

- **HTML5** — semantic markup
- **Bootstrap v5** — responsive component framework
- **Vanilla JavaScript** — dynamic course rendering
- **CSS** — custom branding and layout refinement
- **GitHub Pages** — static site hosting
- **GitHub Actions** — manually run deployment

## Content sources

The resume and the course list come from
[job-o-matic-assistant](https://github.com/andreak3779/job-o-matic-assistant). Do not edit these by
hand:

- [site/data/resume.json](site/data/resume.json) and [site/data/courses.json](site/data/courses.json),
  with their schemas in [schemas/](schemas)
- the blocks of `site/index.html` between `<!-- resume:NAME -->` and `<!-- /resume:NAME -->`

To update the site, from a checkout of this repository:

```sh
jobo export-resume-site --apply --site-dir .
python3 scripts/render_resume.py
git diff
```

Read the diff, commit, push and run the deploy workflow. The rest of `index.html` (the tabs, the
training introduction and the page frame) is edited by hand.

## Accessibility & UX

- Semantic HTML5 structure for screen readers
- Keyboard navigation support
- Skip-link functionality
- Responsive design for all screen sizes
- Compact print layout for PDF export: it leaves out the summary paragraph, the summary cards and
  the course lists, and prints the course count for each topic
- Good color contrast and readable font sizing

## Public repositories

Other public projects on [GitHub](https://github.com/andreak3779):

| Repository | Description |
| --- | --- |
| [job-o-matic-assistant](https://github.com/andreak3779/job-o-matic-assistant) | Python job-search toolkit with a command-line interface and an MCP server |
| [CookingTime](https://github.com/andreak3779/CookingTime) | .NET Framework WinForms app rebuilt as a Blazor WebAssembly app on .NET 10 |
| [MoviesApp](https://github.com/andreak3779/MoviesApp) | Movie collection app with an Angular 22 client, an ASP.NET Core MVC app and a Web API |
| [awk_linux_scripts](https://github.com/andreak3779/awk_linux_scripts) | Linux maintenance scripts |

## Acknowledgements

- This project uses Bootstrap v5 for responsive layouts
- GitHub Pages for static site hosting
- GitHub Copilot for AI-assisted development