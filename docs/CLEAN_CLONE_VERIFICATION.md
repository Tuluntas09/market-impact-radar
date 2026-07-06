# Clean-Copy Verification

## Verdict

**Passed.** Market Impact Radar installs, tests, builds, runs, and completes browser/API smoke checks from a generated-file-free copy without a committed database, `.env` file, secret, dependency directory, or frontend build output.

## Environment

- Date: 2026-07-06
- Operating system: Windows NT 10.0.26200.0
- Python: 3.12.13
- Node.js: 24.15.0
- npm: 11.12.1
- Browser: Microsoft Edge 150.0.4078.48 through the single Playwright Chromium project
- Verification path: `C:\tmp\market-impact-radar-v08a-clean`

## Copy method

A clean directory was created outside the active working tree. Source, lockfiles, documentation, and intentional screenshots were copied while excluding `node_modules`, virtual environments, `dist`, SQLite files, Python/pytest caches, Vite cache, logs, Playwright output, and `.env` files. A pre-install scan confirmed those artifacts were absent.

## Backend installation and results

```powershell
cd C:\tmp\market-impact-radar-v08a-clean\backend
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest -p no:cacheprovider --basetemp C:\tmp\mir-v08a-clean-tests
.venv\Scripts\python.exe -m compileall app
```

Dependency installation succeeded. All 64 tests passed and application compilation succeeded.

## Frontend installation and results

```powershell
cd C:\tmp\market-impact-radar-v08a-clean\frontend
npm ci
npm run test:detail
npm run test:parity
npm run test:compliance
npm run test:accessibility
npm run test:docs
npm run test:browser
npm run build
npm audit --audit-level=moderate
```

Lockfile installation succeeded. All static checks passed, one Chromium smoke passed, the production build passed, and audit reported zero vulnerabilities.

## Startup and API smoke

The browser smoke started Vite successfully from the clean copy. The clean virtual environment started Uvicorn against `C:\tmp\mir-v08a-clean-smoke.db`. Core read, analytics, provider, alert-rule, Asset Detail, and ingestion status/history endpoints returned HTTP 200. Fixture ingestion returned success, unknown Asset Detail returned HTTP 404, and `kap_stub` remained blocked with HTTP 403. Exactly one provider was executable.

## Screenshots and documentation

All seven intentional `docs/assets/*-mobile.png` files were present in the clean copy. `npm run test:docs` verified README features, demo-document boundaries, and screenshot paths.

## Warnings

- FastAPI TestClient emitted the existing Starlette/httpx deprecation warning.
- pip reported that a newer pip release is available; this does not affect the project result.

## README deviations

No command deviation remains. README now uses the reproducible `npm ci` frontend install and includes `npm run test:browser` in validation. A temporary isolated database path was used for smoke verification to avoid writing runtime data into the source copy.

## Generated verification artifacts

The clean directory gained `.venv`, `node_modules`, `dist`, and transient caches only after installation/testing. These are verification outputs, are ignored by the repository, and are not part of the packaged source.