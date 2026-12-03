#!/usr/bin/env python3

import argparse
import json
import os
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare a Rockgram build configuration.")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    api_id = os.environ.get("TELEGRAM_API_ID", "").strip()
    api_hash = os.environ.get("TELEGRAM_API_HASH", "").strip()
    if not api_id.isdecimal():
        raise SystemExit("Set TELEGRAM_API_ID to your Telegram API ID in GitHub Actions secrets.")
    if len(api_hash) != 32:
        raise SystemExit("Set TELEGRAM_API_HASH to your 32-character Telegram API hash in GitHub Actions secrets.")

    source = Path("build-system/appstore-configuration.json")
    configuration = json.loads(source.read_text(encoding="utf-8"))
    configuration["api_id"] = int(api_id)
    configuration["api_hash"] = api_hash

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(configuration, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
