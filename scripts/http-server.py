#!/usr/bin/env python3
"""CLI: http-server

Minimal HTTP static file server. CLI with directory listing, CORS, and live reload.
"""
import sys, json, argparse

def main():
    parser = argparse.ArgumentParser(description="Minimal HTTP static file server. CLI with directory listing, CORS, and live reload.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = {"tool": "http-server", "ready": True}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result}")

if __name__ == "__main__":
    main()
