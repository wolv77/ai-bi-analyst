FORBIDDEN_KEYWORDS = [
    "DROP",
    "DELETE",
    "UPDATE",
    "INSERT",
    "ALTER",
    "TRUNCATE",
    "REPLACE",
    "ATTACH",
    "DETACH",
    "PRAGMA",
    "EXEC"
]


def validate_sql(sql: str) -> bool:
    """
    Allow only safe SELECT statements.
    """

    sql_upper = sql.upper().strip()

    if not sql_upper.startswith("SELECT"):
        raise ValueError(
            "Only SELECT statements are allowed."
        )

    for keyword in FORBIDDEN_KEYWORDS:

        if keyword in sql_upper:
            raise ValueError(
                f"Forbidden SQL keyword detected: {keyword}"
            )

    if ";" in sql_upper[:-1]:
        raise ValueError(
            "Multiple SQL statements are not allowed."
        )

    return True