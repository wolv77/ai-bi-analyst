import pandas as pd

from app.core.db import engine

query = """
SELECT *
FROM sales
"""

df = pd.read_sql(query, engine)

print(df)