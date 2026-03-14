from sqlalchemy import text
from app.database import SessionLocal


def execute_query(sql):

    db = SessionLocal()

    result = db.execute(text(sql))

    rows = result.fetchall()

    db.close()

    return [dict(row._mapping) for row in rows]