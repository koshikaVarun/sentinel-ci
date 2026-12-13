# Sentinel CI — Automated DevSecOps & Container Delivery Pipeline

![Sentinel CI Check](https://github.com/koshikaVarun/sentinel-ci/actions/workflows/ci.yml/badge.svg)

A Python health-check worker packaged as a hardened container and delivered through an automated GitHub Actions CI/CD and DevSecOps pipeline.

## Pipeline Architecture

1. **Matrix Quality & Security Gates (`verify-code`):**
   - Runs in parallel across **Python 3.11** and **Python 3.12** on every push and pull request.
   - Enforces code formatting and static analysis with **Ruff** (`ruff check .`).
   - Executes automated unit tests with **Pytest** (`pytest -v`).
   - Validates runtime secret injection using encrypted GitHub Actions secrets (`SENTINEL_API_KEY`).

2. **Container Build, Smoke Test & Trivy Scan (`build-and-push`):**
   - Builds the container image using **Docker Buildx** with GitHub Actions layer caching (`type=gha`).
   - Loads the image locally (`load: true`) and executes an ephemeral smoke test (`docker run --rm`).
   - Scans OS and Python library layers with **Trivy**, failing the build on fixable `CRITICAL` CVEs (`exit-code: "1"`) and uploading SARIF reports to **GitHub Code Scanning**.

3. **Registry Delivery & Branch Guardrails:**
   - Publishes verified images to **GitHub Container Registry (`ghcr.io`)** tagged with both the immutable commit SHA (`${{ github.sha }}`) and `:latest` on merges to `main`.
   - Protected `main` branch enforces pull requests and passing matrix checks before merge.