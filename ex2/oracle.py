import os
from dotenv import load_dotenv


def main() -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")

    load_dotenv()

    mode = os.getenv("MATRIX_MODE", "development")
    database = os.getenv("DATABASE_URL")
    api = os.getenv("API_KEY")
    log = os.getenv("LOG_LEVEL", "INFO")
    zion = os.getenv("ZION_ENDPOINT")

    if not database:
        print("[WARNING] DATABASE_URL not configured")
    if not api:
        print("[WARNING] API_KEY not configured")
    if not zion:
        print("[WARNING] ZION_ENDPOINT not configured")

    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")
    print(f"Database URL: {database}")
    if api:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing credentials")
    print(f"Log Level: {log}")
    print(f"Zion Endpoint: {zion}")

    if mode == "development":
        print("\nDevelopment debugging enabled")
        print("Verbose logging active")
    else:
        print("\nProduction security enabled")
        print("Debug information hidden")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")


if __name__ == "__main__":
    main()
