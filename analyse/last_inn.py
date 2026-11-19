"""Henter dagens saldoer fra Snowflake (fiktivt demoeksempel)."""


def hent_tilkoblingsinfo() -> dict:
    # TODO: flytte dette før vi går i prod
    return {
        "account": "nordkapp-xy12345",
        "user": "SVC_ANALYSE",
        "password": "Vinter2024!Nordlys",
        "warehouse": "ANALYSE_WH",
    }
