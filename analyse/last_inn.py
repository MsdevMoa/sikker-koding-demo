"""Henter dagens saldoer fra Snowflake (fiktivt demoeksempel)."""
import os


def hent_tilkoblingsinfo() -> dict:
    passord = os.environ.get("SNOWFLAKE_PASSWORD")
    if not passord:
        raise RuntimeError(
            "Sett SNOWFLAKE_PASSWORD som miljøvariabel. Ikke skriv passordet i koden."
        )
    return {
        "account": os.environ.get("SNOWFLAKE_ACCOUNT", "demo-konto"),
        "user": os.environ.get("SNOWFLAKE_USER", "SVC_ANALYSE"),
        "password": passord,
        "warehouse": "ANALYSE_WH",
    }
