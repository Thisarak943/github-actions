# GitHub Actions practice: Python app

A tiny Python command-line app plus two GitHub Actions workflows. It uses only Python's standard library, so there are no packages to install.

## Run it locally

```powershell
python app.py
python -m unittest discover -s tests -v
```

Change the greeting with environment variables:

```powershell
$env:APP_NAME = "My practice app"
$env:GREETING_NAME = "Ada"
python app.py
```

Expected output: `My practice app: Hello, Ada!`

## Get it onto GitHub

Create an empty repository on GitHub, then run these commands from this folder (replace the URL with your repository's URL):

```powershell
git init
git add .
git commit -m "Add Python Actions practice project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Open the repository's **Actions** tab. The push to `main` starts the CI workflow. Opening a pull request targeting `main` starts it again. You can also start it from **Actions → CI → Run workflow**.

## What CI does

`.github/workflows/ci.yml` is the continuous-integration workflow:

1. **Trigger (`on`)**: run on pushes to `main`, pull requests targeting `main`, or a manual dispatch.
2. **Runner (`runs-on`)**: GitHub creates a temporary Ubuntu virtual machine for each job.
3. **Checkout and setup**: actions fetch the repository and install the requested Python version.
4. **Matrix**: `test` runs independently on Python 3.11 and 3.12. A matrix helps catch version-specific failures.
5. **Test**: the runner invokes Python's built-in `unittest` test runner.
6. **Dependency (`needs`)**: `package` starts only after every matrix test succeeds.
7. **Artifact**: the package job creates a ZIP and uploads it. Find it on the workflow run's summary page; artifacts are downloadable build outputs, not source-control files.

To see CI catch a failure, change an expected value in `tests/test_app.py`, push the change on a branch, and open a pull request......git  Then restore the value and push again.

## Variables, contexts, and secrets

- **Workflow variables** are non-sensitive configuration. This workflow reads the optional repository variables `APP_NAME` and `APP_ENV` using `${{ vars.APP_NAME }}` and `${{ vars.APP_ENV }}`. Their defaults are `GitHub Actions Demo` and `ci`. To try this, go to **Settings → Secrets and variables → Actions → Variables → New repository variable**, add `APP_ENV` with a value such as `practice`, and run the workflow again.
- **Environment variables** are values available to a process in a step or job. `APP_ENV` is set from the `APP_ENV` repository variable or defaults to `ci`; `APP_NAME` is passed to the app/workflow from its repository variable. In shell commands on Ubuntu, use `$APP_NAME`; in Python, use `os.getenv("APP_NAME")`.
- **Contexts** provide event and workflow data in expressions. Examples here: `${{ matrix.python-version }}`, `${{ github.sha }}`, `${{ vars.APP_NAME }}`, `${{ vars.APP_ENV }}`, and `${{ github.token }}`. `${{ ... }}` is evaluated by Actions; `$NAME` is expanded by the runner's shell.
- **Secrets** are for sensitive values such as deployment credentials. Store them under **Settings → Secrets and variables → Actions → Secrets**, then reference them as `${{ secrets.SECRET_NAME }}`. Never print a secret, put one in source code, or pass one to an untrusted pull-request workflow. This demo needs no custom secret.
- **`GITHUB_TOKEN`** (`${{ github.token }}`) is a short-lived token Actions creates for a run. The release workflow gives it `contents: write` only for the publishing job so it can create a GitHub Release. Other jobs have read-only permissions. Review permissions before adding any workflow action.

## What CD does

`.github/workflows/release.yml` demonstrates a small continuous-delivery path:

1. Push a version tag such as `v1.0.0` to trigger the workflow.
2. The `test` job must pass before `publish` can run.
3. `publish` builds the ZIP and uses the scoped `GITHUB_TOKEN` to create a GitHub Release and attach the ZIP.

Try it after pushing your project to GitHub:

```powershell
git tag v1.0.0
git push origin v1.0.0
```

The result appears under the repository's **Releases** page. This is a real publishing action, so only push a tag when you intend to create a release. Delete the practice release/tag from GitHub if you want to repeat the same version; preferably use a new version tag each time.

CI checks changes continuously; CD takes a verified build and delivers it to a destination. This example delivers a ZIP to GitHub Releases rather than deploying a server.

## Practice ladder

1. Add a test and change `app.py` until it passes.
2. Add Python 3.13 to the matrix and observe the separate matrix job.
3. Add a job-level or step-level environment variable and print a non-sensitive value.
4. Add a step with `if: github.event_name == 'workflow_dispatch'` and compare manual vs push runs.
5. Add a job that runs only for tags; inspect how `needs` and job results affect the workflow.
6. Read each run's **workflow file**, **job graph**, **step logs**, and **Artifacts** before changing the workflow.

For each practice change, predict which trigger fires, what jobs run, and whether a failed test allows packaging/releasing. Then check your prediction in the Actions run.
