# Resume Website

A clean, responsive static resume website for Andrea Kaplen built with HTML5, Bootstrap v5, vanilla JavaScript, and CSS. The site is hosted on GitHub Pages and includes dynamic course rendering and print-to-PDF functionality.

## Project description

A lightweight, static resume site built with semantic HTML5, Bootstrap v5 components, and vanilla JavaScript. The site dynamically renders completed Pluralsight courses from JSON data, includes responsive design, professional styling, and a print stylesheet for PDF export. Key features:
- Responsive navigation and layout with Bootstrap v5
- Dynamic course rendering from [data/completed_courses_with_type.json](site/data/completed_courses_with_type.json)
- Resume content maintained in [site/index.html](site/index.html)
- Print-friendly styles for exporting as PDF
- Deployment to GitHub Pages with a manually run GitHub Actions workflow

## Project structure

```
├── README.md                           — this file
├── site/                               — deployed site folder
│   ├── .nojekyll                       — disable Jekyll processing for GitHub Pages
│   ├── index.html                      — main resume page
│   ├── data/
│   │   └── completed_courses_with_type.json  — course data by type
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
2. Configures GitHub Pages
3. Uploads only the `site/` folder as a GitHub Pages artifact
4. Deploys the artifact to GitHub Pages

**Live site**: <https://andreak3779.github.io/Resume_Site/>

## How to view

### Online
- Visit the live GitHub Pages site: <https://andreak3779.github.io/Resume_Site/>

### Locally
1. Open [site/index.html](site/index.html) in a browser, or
2. Run a local static server from the project root:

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
- Course data: [site/data/completed_courses_with_type.json](site/data/completed_courses_with_type.json) (grouped by type: Course, Lab)

## Accessibility & UX

- Semantic HTML5 structure for screen readers
- Keyboard navigation support
- Skip-link functionality
- Responsive design for all screen sizes
- Print-friendly layout for PDF export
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