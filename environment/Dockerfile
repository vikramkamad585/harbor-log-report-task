# Approved Python base image, pinned to an immutable sha256 digest for
# reproducibility. Never use `latest` or a floating tag.
FROM python:3.13-slim@sha256:eb43ff125d8d58d7449dcba7d336c23bcac412f526d861db493b9994d8010280

# Bake the verifier dependencies into the image at build time so the verifier
# never has to download anything (the runtime has no internet access).
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is copied into the agent environment. Solution files and
# tests are deliberately NOT part of this image.
COPY access.log /app/access.log
