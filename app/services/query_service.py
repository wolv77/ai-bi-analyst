import pandas as pd
from sqlalchemy import text

from app.core.db import engine
from app.utils.validators import validate_sql


def execute_query(sql: str) -> pd.DataFrame:
    """
    Validate and execute SQL query.
    """

    validate_sql(sql)

    with engine.connect() as connection:
        result = pd.read_sql(
            text(sql),
            connection
        )

    return result