# Resume Website

A clean, responsive static resume website for Andrea Kaplen built with HTML5, Bootstrap v5, vanilla JavaScript, and CSS. The site is hosted on GitHub Pages and includes dynamic course rendering and print-to-PDF functionality.

## Project description

A lightweight, static resume site built with semantic HTML5, Bootstrap v5 components, and vanilla JavaScript. The site dynamically renders completed Pluralsight courses from JSON data, includes responsive design, professional styling, and a print stylesheet for PDF export. Key features:
- Responsive navigation and layout with Bootstrap v5
- Completed courses grouped by topic, from [data/courses.json](site/data/courses.json)
- Resume content maintained in [site/index.html](site/index.html)
- Print-friendly styles for exporting as PDF
- Deployment to GitHub Pages with a manually run GitHub Actions workflow

## Project structure

```
├── README.md                           — this file
├── schemas/
│   └── courses.schema.json             — shape of the course data (generated)
├── scripts/
│   ├── check_site.py                   — checks run before every deploy
│   └── requirements-check.txt          — pinned packages for that check
├── site/                               — deployed site folder
│   ├── .nojekyll                       — disable Jekyll processing for GitHub Pages
│   ├── index.html                      — main resume page
│   ├── data/
│   │   └── courses.json                — completed courses by topic (generated)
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
2. Checks the site, and stops if the course data does not match its schema, a topic id is used twice,
   or a file under `site/` looks like it holds an email address or phone number
3. Configures GitHub Pages
4. Uploads only the `site/` folder as a GitHub Pages artifact
5. Deploys the artifact to GitHub Pages

To run the same check locally:

```sh
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements-check.txt
.venv/bin/python scripts/check_site.py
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

- Resume details: [site/index.html](site/index.html)
- Course data: [site/data/courses.json](site/data/courses.json) and
  [schemas/courses.schema.json](schemas/courses.schema.json). Both are written by
  `jobo export-resume-site` from
  [job-o-matic-assistant](https://github.com/andreak3779/job-o-matic-assistant); do not edit them by
  hand:

  ```sh
  jobo export-resume-site --apply --site-dir path/to/Resume_Site
  ```

## Accessibility & UX

- Semantic HTML5 structure for screen readers
- Keyboard navigation support
- Skip-link functionality
- Responsive design for all screen sizes
- Print-friendly layout for PDF export (course counts by topic, without the course lists)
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