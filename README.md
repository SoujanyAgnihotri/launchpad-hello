# launchpad-hello

A tiny app for testing LaunchPad's first real builds.

Every push to `main` runs `.github/workflows/build.yml`, which:

1. builds the container image from the `Dockerfile`
2. starts it and checks that it responds
3. stores it in GitHub's container registry, tagged `latest` and with the commit ID

Run it locally with Python:

```
python app.py
```

Then open http://localhost:8080.
