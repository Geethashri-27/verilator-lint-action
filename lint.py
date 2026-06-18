#!/usr/bin/env python3
import json
import subprocess
import sys
import os

files = sys.argv[1].split()

results = []

for file in files:
    try:
        subprocess.run(
            ["verilator", "--lint-only", file],
            check=True,
            capture_output=True,
            text=True
        )

        results.append({
            "file": file,
            "status": "PASS"
        })

    except subprocess.CalledProcessError:
        results.append({
            "file": file,
            "status": "FAIL"
        })

result_json = json.dumps({"results": results})

with open(os.environ["GITHUB_OUTPUT"], "a") as f:
    f.write(f"result-json={result_json}\n")

print(result_json)
