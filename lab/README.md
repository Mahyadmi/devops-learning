# Status service lab

Use Python 3 in this folder. No packages or cloud accounts are needed. This example is for local practice only.

```sh
python3 -m unittest -v
MESSAGE=welcome python3 app.py
```

In a second terminal, check both routes.

```sh
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/
```

Expect `ok` and `welcome`. Stop the server with Ctrl+C. For Day 30, restart with `MESSAGE=wrong python3 app.py` and repeat both checks. Restore the intended message and verify again.

## Optional tools

- For Docker, run `docker build -t status:v1 .` here. Follow Days 6–10 for container and Compose exercises.
- Study `workflow.yaml` on Days 11–12. To try it on a practice fork, place it at `.github/workflows/test.yaml` in the repository root and open a pull request.
- Read `kubernetes.yaml` on Days 16–20. It assumes a disposable local cluster with the image status:v1 already loaded on each node. No live cluster is needed to work through the scenarios.
- Use Terraform 1.5 or newer inside `terraform/` on Days 21–24. The sample stores a number using the built-in provider. Review the proposed changes without applying them.
