#!/bin/bash
# Verifier entrypoint.
#
# pytest and pytest-json-ctrf are baked into the environment image
# (environment/Dockerfile). This script installs nothing and needs no
# internet access: no pip, no uv, no curl. It just runs plain pytest,
# emits a CTRF report, and writes the reward.

mkdir -p /logs/verifier

# Run the tests, writing a CTRF JSON report via the pytest-json-ctrf plugin.
# Do not use `set -e` here: we need to inspect pytest's exit code and always
# write a reward, even when tests fail.
pytest /tests/test_outputs.py -rA -p no:cacheprovider --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
