# CSCI313 — Lab 03: Build Automation & CI/CD

A small Python calculator project demonstrating automated testing, website building,
Docker image building, artifact publishing and optional continuous deployment with GitHub Actions.
The website is a static report generated from the Python calculator, not an interactive calculator or a Python backend.

[![Lab 03 CI/CD](https://github.com/abdelrahmanhesham2007/lab3/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/abdelrahmanhesham2007/lab3/actions/workflows/ci-cd.yml)

## Run locally

Requires Python 3.12 (no third-party Python dependencies).

```bash
python -m unittest discover -s tests -v
python build.py
python -m http.server 8000 --directory dist
```

Open http://localhost:8000 to view the generated page.

## Docker (optional locally)

```bash
docker build -t lab03-calculator .
docker run --rm -p 8080:80 lab03-calculator
```

Open http://localhost:8080. The CI workflow builds the image but does not publish it to a container registry.

## Pipeline

```mermaid
flowchart LR
    A[Source checkout] --> B[Unit tests]
    B --> C[Build website]
    C --> D[Build Docker image]
    D --> E[Upload website artifact]
    E --> F[Deploy to GitHub Pages]
```

- CI runs on pushes and pull requests targeting `main`, and on manual dispatch.
- Tests must pass before the build runs.
- The built website is uploaded as `lab03-website` in the Actions run.
- CD deploys the static website only on `main` after CI passes, once Pages is enabled.
- Pull requests do not deploy. Failed builds do not deploy.

## Enable continuous deployment

1. Use a GitHub repository eligible for Pages (a public repository works on GitHub Free).
2. In repository **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**.
3. In **Settings → Secrets and variables → Actions → Variables**, create a repository variable named `ENABLE_PAGES` with value `true`.
4. Go to **Actions → Lab 03 CI/CD → Run workflow**, select `main`, and run it.
5. After success, open the deployment URL shown in the `deploy` job.

If Pages is unavailable, leave the variable unset. CI and artifact publishing still run,
but the deployment job will be skipped.

## Demonstrate the lab

1. Open Actions and inspect the test-and-build job and its seven tests.
2. Download the website artifact from the run.
3. Enable Pages and run the workflow again to demonstrate deployment.
4. Optionally introduce a wrong arithmetic result in a separate branch and open a pull request.
   Observe that failing tests stop the pipeline, then fix the function.

## References

- CSCI313 Lab 03 slides: Build Automation & CI/CD with GitHub Actions.
- [GitHub Actions: Building and testing Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)
- [GitHub Pages: Custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
