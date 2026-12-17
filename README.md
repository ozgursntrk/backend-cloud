# backend-cloud – Backend server 2 (Azure VM)

Mini Project 4, EE 471. A small **Django** image service that runs in a **Docker container
on a Linux VM in Azure**. The Flutter app's *colorize* button sends the AI-generated
painting here.

| Method | URL | Body | Answer |
|---|---|---|---|
| GET | `/` | – | `{"service": "backend-cloud", "version": "X.Y.Z"}` |
| POST | `/get/resolution` | form-data `image` (or raw image bytes) | `{"width", "height", "resolution", "megapixels", "mode", "format", "size_bytes"}` |
| POST | `/convert/grayscale` | form-data `image` (or raw image bytes) | the same image in grayscale, `image/png` |

Every request is logged to stdout, so it appears in `docker logs -f backend-cloud`.

## CI/CD (same structure as the Week 11–12 in-class exercise)

| Workflow | When | What |
|---|---|---|
| `ci_linting.yaml` | pull request | ruff lint + format check + Django tests |
| `ci_version.yaml` | push to main | lint + tests, then **semantic-release**: `fix:` → X.Y.Z+1, `feat:` → X.Y+1.0, `BREAKING CHANGE` → X+1.0.0; writes `VERSION` + `CHANGELOG.md`, tag + GitHub release |
| `cd_cloud.yaml` | after a successful versioning run | runs **on the VM** (self-hosted runner): `docker build -t backend-cloud:<version>`, replaces the container on port 8000, health check |

Version history: **1.0.0** – `/get/resolution` (X.Y.Z), **1.1.0** – `/convert/grayscale` (X.Y+1.Z).

## Local run

```bash
pip install -r requirements-dev.txt
python manage.py test imagetools
python manage.py runserver 0.0.0.0:8000
# or
docker build -t backend-cloud . && docker run -p 8000:8000 backend-cloud
```

**Cost:** the VM is a low-tier Ubuntu image (Standard_B1s). Delete the resource group when
the assignment is finished.
