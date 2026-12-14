<div align="center">

# 📊 GradeBook: A Python App with a Complete CI/CD Pipeline

**A small Python app (command line + neon web interface) that turns marks into averages, letter grades and pass/fail results, protected by automated tests that run on every push with GitHub Actions.**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Ruff](https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)

[![CI](https://github.com/scientistayat-engineer/gradebook-cicd/actions/workflows/ci.yml/badge.svg)](https://github.com/scientistayat-engineer/gradebook-cicd/actions/workflows/ci.yml)
![Coverage](https://img.shields.io/badge/Coverage-≥90%25-22c55e?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)
![Made with love](https://img.shields.io/badge/Made_with-❤-ef4444?style=flat-square)

[**🚀 Live Demo**](https://YOUR-APP.vercel.app) · [**📂 Repository**](https://github.com/scientistayat-engineer/gradebook-cicd) · [**⚙️ Actions**](https://github.com/scientistayat-engineer/gradebook-cicd/actions)

</div>

---

## 📖 Table of Contents

1. [About the project](#-about-the-project)
2. [Features](#-features)
3. [Project structure](#-project-structure)
4. [Getting started](#-getting-started)
5. [Web interface](#-web-interface)
6. [Running the tests](#-running-the-tests)
7. [The CI/CD pipeline](#-the-cicd-pipeline)
8. [CI/CD task walkthrough: failure and fix](#-cicd-task-walkthrough-failure-and-fix)
9. [Deploy to Vercel](#-deploy-to-vercel)
10. [Author](#-author)

---

## 🎯 About the project

This repository is my **CI/CD task submission**. The goal:

1. Create a simple Python application.
2. Push the code to GitHub.
3. Configure **GitHub Actions** to run automated tests on every push.
4. **Simulate a failure and fix it.**
5. Make sure the pipeline passes successfully.

The app itself is **GradeBook**, a command-line tool for calculating averages, letter grades and class summaries.

## ✨ Features

- 🧮 Average of any number of marks (rounded to 2 decimals)
- 🔤 Letter grades: **A** (90+), **B** (80+), **C** (70+), **D** (60+), **F**
- ✅ Pass / fail result (pass mark: 50)
- 🏫 Class summary: every student's grade, class average and top student
- 🛡️ Input validation (marks must be numbers from 0 to 100)
- 🖥️ A neon web interface (calculator and class report, dark and light mode) powered by a FastAPI backend
- 🧪 32 automated tests with 96% coverage

## 📁 Project structure

```
gradebook-cicd/
├── gradebook/
│   ├── __init__.py        # package + version
│   ├── __main__.py        # enables: python -m gradebook
│   ├── core.py            # grading logic (pure functions)
│   ├── cli.py             # command-line interface
│   └── api.py             # FastAPI backend + website server
├── app.py                 # entry point for Vercel
├── vercel.json            # Vercel configuration
├── web/
│   ├── index.html         # website markup
│   ├── style.css          # neon design, dark/light themes
│   └── script.js          # website logic
├── tests/
│   ├── test_core.py       # logic tests (grade boundaries, validation, summary)
│   ├── test_cli.py        # command-line tests
│   └── test_api.py        # web API tests
├── .github/workflows/
│   └── ci.yml             # GitHub Actions pipeline
├── docs/screenshots/      # workflow screenshots (failed and passed)
├── requirements.txt
├── requirements-dev.txt   # pytest, pytest-cov, ruff
├── pyproject.toml         # pytest, coverage and Ruff settings
├── LICENSE
└── README.md
```

## 🚀 Getting started

**Requirements:** Python 3.11 or newer and Git.

```bash
# 1. Clone the repository
git clone https://github.com/scientistayat-engineer/gradebook-cicd.git
cd gradebook-cicd

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS / Linux

# 3. Install the dependencies
pip install -r requirements-dev.txt

# 4a. Run the command-line app
python -m gradebook --name Ayesha 85 92 78

# 4b. ...or run the website
uvicorn gradebook.api:app --reload      # then open http://127.0.0.1:8000
```

Example output:

```
Report for Ayesha
  Subjects : 3
  Average  : 85.0
  Grade    : B
  Result   : PASS
```

Use the logic in your own code:

```python
from gradebook.core import calculate_average, get_grade, class_summary

print(calculate_average([80, 90, 100]))   # 90.0
print(get_grade(90))                      # A
print(class_summary({"Ayesha": [90, 95], "Bilal": [40, 50]})["top_student"])  # Ayesha
```

## 🖥️ Web interface

Start the website with `uvicorn gradebook.api:app --reload` and open **http://127.0.0.1:8000**.

| Calculator | Class report |
|:---:|:---:|
| ![Calculator](docs/screenshots/frontend-calculator.png) | ![Class report](docs/screenshots/frontend-class-report.png) |

- **Calculator:** add any number of subjects and get the average (animated gauge), letter grade, pass/fail result and a bar for every subject.
- **Class report:** enter several students and get the class average, the top student and a full table.
- **Recent results** are remembered in the browser, and there is a dark/light mode toggle.
- The page also shows the live **CI status badge** of this repository.

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/grade` | Average, grade and pass/fail for one student |
| `POST` | `/api/class` | Class report (every student, class average, top student) |
| `GET` | `/api/health` | Health check |
| `GET` | `/docs` | Interactive API documentation (Swagger) |

## 🧪 Running the tests

```bash
pytest -v                                          # run all tests
pytest --cov=gradebook --cov-report=term-missing   # with a coverage report
ruff check .                                       # lint
```

## 🔄 The CI/CD pipeline

The workflow in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs **automatically on every push** (to any branch) and on every pull request. It can also be started manually from the Actions tab.

```mermaid
flowchart LR
    A[git push] --> B{GitHub Actions}
    B --> C[Lint with Ruff]
    B --> D[Tests on Python 3.11]
    B --> E[Tests on Python 3.12]
    C --> F{All green?}
    D --> F
    E --> F
    F -->|Yes| G[✅ Pipeline passed]
    F -->|No| H[❌ Pipeline failed: fix and push again]
```

| Job | What it does |
|---|---|
| **Lint (Ruff)** | Checks code style and common mistakes |
| **Tests (Python 3.11)** | Runs all tests with coverage (must stay at 90% or more) and a smoke test of the CLI |
| **Tests (Python 3.12)** | Same as above on a newer Python version |

If any job fails, the push gets a red ❌. When everything passes it gets a green ✅.

## 🐞 CI/CD task walkthrough: failure and fix

To prove that the pipeline really protects the code, I **introduced a bug on purpose**, watched the pipeline fail, fixed it and watched it pass.

| Step | What I did | Result |
|:---:|---|:---:|
| 1 | Pushed the working app | ✅ Passed |
| 2 | **Simulated a failure:** changed the A-grade rule in `get_grade` from `score >= 90` to `score > 90`, so a score of exactly 90 became a B | ❌ Failed |
| 3 | Read the failing tests in the workflow log: `assert 'B' == 'A'` (2 tests failed, 30 passed) | 🔍 Found the bug |
| 4 | **Fixed it:** restored `score >= 90` and pushed again | ✅ Passed |

### ✅ First successful run

![First successful run](docs/screenshots/01-first-run-passed.png)

### ❌ Failed run (simulated bug)

![Failed pipeline](docs/screenshots/02-pipeline-failed.png)

The failing test, as shown in the logs:

![Failed test logs](docs/screenshots/03-failed-test-logs.png)

### ✅ Fixed and passing

![Pipeline fixed](docs/screenshots/04-pipeline-fixed.png)

![All jobs passed](docs/screenshots/05-all-jobs-passed.png)

**What I learned:** a boundary bug like `>` instead of `>=` is easy to miss by eye, but a boundary test catches it immediately. CI makes sure nobody (including me) can merge broken code by accident.

## 🚀 Deploy to Vercel

The website is ready to deploy on [Vercel](https://vercel.com) (free plan is enough). No API keys or environment variables are needed.

1. Push the repository to GitHub.
2. Go to [vercel.com/new](https://vercel.com/new), sign in with GitHub and **import** this repository.
3. Keep the defaults (Framework Preset: **Other**) and click **Deploy**.
4. Open the generated link. Try the calculator and visit `/api/health` and `/docs`.

`app.py` exposes the FastAPI app, and `vercel.json` tells Vercel to bundle the `gradebook/` and `web/` folders. After the first deployment, **every push to `main` is deployed automatically**, and every other branch or pull request gets its own preview link.

## 👩‍💻 Author

**Anushay Ayat**

[![GitHub](https://img.shields.io/badge/GitHub-scientistayat--engineer-181717?style=for-the-badge&logo=github)](https://github.com/scientistayat-engineer)

---

<div align="center">

Released under the [MIT License](LICENSE).

</div>
