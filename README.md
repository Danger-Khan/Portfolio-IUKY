# Imaad Ullah Khan Yameen · Engineering Portfolio

[![Live site](https://img.shields.io/badge/live-danger--khan.github.io%2FPortfolio--IUKY-f97316)](https://danger-khan.github.io/Portfolio-IUKY/)
[![Site check](https://github.com/Danger-Khan/Portfolio-IUKY/actions/workflows/check.yml/badge.svg)](https://github.com/Danger-Khan/Portfolio-IUKY/actions/workflows/check.yml)
[![Static site](https://img.shields.io/badge/stack-HTML%20%C2%B7%20CSS%20%C2%B7%20vanilla%20JS-334155)](#how-it-is-built)

Personal portfolio of **Engr. Imaad Ullah Khan Yameen**, industrial engineer from
Peshawar, Pakistan (BS Industrial Engineering, UET Peshawar, CGPA 3.75/4.00). It covers
quality and manufacturing work, GIS and remote sensing, CAD/CAM, and applied AI, with
working tools rather than screenshots.

**Live site:** https://danger-khan.github.io/Portfolio-IUKY/

[![The portfolio home page](.github/preview.jpg)](https://danger-khan.github.io/Portfolio-IUKY/)

## What is on the site

Everything sits on one page, `index.html`, as groups of cards that expand in place.

| Section | What it holds |
| --- | --- |
| Experience | Work and leadership history (PCSIR, SK Engineering, FYDP and design-team roles) |
| Credentials | Certifications, with the full list in the [CV](./Assets/resume/cv.html) |
| **AI Projects** | Forecasting Lab, Image Lab, NLP Lab, Resume & CV Builder. All run in the browser with no upload |
| **GIS Projects** | KP Marble Slurry Risk Portal, land surface temperature, Peshawar multi-hazard, land use / land cover, population and regression maps |
| **Mechanical Projects** | Pen plotter, filament recycler and gate, injection mould design, DfAM specimens, Slicer Lab, CAM output, component gallery |
| **Creative Projects** | Interactive 3D world, isometric portfolio room, [Dreamforge image generator](https://perchance.org/dangerkhan-dreamforge), graphic and motion design |
| Programming | Jhagra Atelier Ledger (ERP), Horizon 2026 calendar, Py Compiler, Web Games Arcade, 12 languages with a page each |
| DIY | ESP32 Station, automation controller, IoT monitoring unit |
| E-Games | Games played, with player IDs |
| Feedback | A visitor feedback form stored in the visitor's own browser |

Documents:

- [Resume / CV](./Assets/resume/cv.html): education, credentials and full work history
- [ATS resume](./Assets/resume/ATS_Resume.html): single-column A4 for applicant tracking systems
- [FYDP: UAV inventory automation](./Assets/vid/index.html): final-year design project dashboard (3rd position)
- [Claude Code build log](./Assets/Claude%20Code/index.html): how parts of this site were built with an AI coding tool, mistakes included

## How it is built

- **Pages:** hand-written HTML and CSS; Tailwind on the main page and a few tools
- **Logic:** vanilla JavaScript. The AI labs are written from scratch with no ML libraries:
  linear, polynomial and neural-network regression, k-means colour extraction,
  lexicon sentiment analysis, a nearest-neighbour OCR reading a hand-built bitmap font,
  a grammar-tagging "Slicer", and a small coordinate MLP trained in the browser
- **3D:** Three.js (STL / G-code viewer, 3D world) and React with Three.js (isometric room)
- **Companion tools:** Python command-line versions of most browser tools, and a second OCR in Perl,
  so the logic can be checked outside the browser
- **Hosting:** GitHub Pages, served as is with no build step. Fonts, icons and libraries are bundled
  under `Assets/vendor` and `Assets/node_modules`, so the site does not depend on a CDN

## Repository layout

| Path | Contents |
| --- | --- |
| `index.html` | The site |
| `Assets/Projects/` | AI, GIS, Mechanical and Creative project files and tools |
| `Assets/Hobbies/` | Programming, DIY and E-Games content |
| `Assets/resume/`, `Assets/PDF Files/`, `Assets/Certifications/` | CV, resume, portfolio PDF and certificates |
| `Assets/vendor/`, `Assets/node_modules/` | Bundled third-party libraries (Tailwind, Font Awesome, Three.js, React) |
| `Validation & Testing/` | PowerShell checks for pages, links, games and keyboard access |
| `.github/` | Link check that runs on every pull request, issue and PR templates |
| `index.py`, `index.js`, `Index.php`, `index.c++`, `index.sql`, `Index.css` | The same small entry banner written in six languages, each reading the live `index.html` |

## Running it locally

```bash
git clone https://github.com/Danger-Khan/Portfolio-IUKY.git
cd Portfolio-IUKY
python -m http.server 8000
# open http://localhost:8000/
```

Check the links before pushing a change:

```bash
python .github/scripts/check_links.py index.html
```

On Windows, the fuller checks are in `Validation & Testing/` (`validate.ps1`, `index_test.ps1`,
`interaction_test.ps1`, `games_test.ps1`).

## Policies

[Site policy](POLICY.md) · [Accessibility](ACCESSIBILITY.md) · [Security](SECURITY.md) ·
[Contributing](CONTRIBUTING.md) · [Licence](LICENSE)

## Contact

- LinkedIn: [Imaad Ullah Khan Yameen](https://www.linkedin.com/in/imaad-ullah-khan-yameen/)
- Email: yameenimaad@gmail.com

© 2026 Imaad Ullah Khan Yameen. All rights reserved; see [LICENSE](LICENSE).
