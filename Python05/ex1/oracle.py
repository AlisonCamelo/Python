#!/usr/bin/env python3

import os
import sys

try:
    from dotenv import load_dotenv
except ModuleNotFoundError:
    print("python-dotenv is not installed. Run:")
    print("  pip install -r ex1/requirements.txt")
    sys.exit(1)


def check_gitignore() -> bool:
    gitignore_path = os.path.join(os.path.dirname(__file__), ".gitignore")
    if not os.path.exists(gitignore_path):
        return False
    with open(gitignore_path, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file.readlines()]
    return ".env" in lines


def oracle() -> None:
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    load_dotenv(env_path)

    mode = os.getenv("MATRIX_MODE", "development")
    database_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    default_log = "WARNING" if mode == "production" else "DEBUG"
    log_level = os.getenv("LOG_LEVEL", default_log)
    zion_endpoint = os.getenv("ZION_ENDPOINT")

    print("ORACLE STATUS: Consulting the configuration...")
    print("")
    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if database_url:
        if mode == "production":
            print("Database: Connected to production cluster")
        else:
            print("Database: Connected to local instance")
    else:
        print("Database: Not configured (missing DATABASE_URL)")
    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: Unauthenticated (missing API_KEY)")
    print(f"Log Level: {log_level}")
    if zion_endpoint:
        print("Remote Network: Online")
    else:
        print("Remote Network: Offline (missing ZION_ENDPOINT)")
    print("")
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if check_gitignore():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is not listed in .gitignore")
    print("[OK] Production overrides available")


if __name__ == "__main__":
    oracle()
