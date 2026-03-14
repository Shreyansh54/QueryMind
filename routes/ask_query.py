from fastapi import APIRouter
import time

from ai_engine.sql_generator import generate_sql
from services.query_executor import execute_query

router = APIRouter()

@router.post("/ask")
def ask_question(question: str):

    # start timer
    start_time = time.time()

    # generate SQL using LLM
    sql = generate_sql(question)

    # execute query
    result = execute_query(sql)

    # end timer
    end_time = time.time()

    execution_time = round(end_time - start_time, 3)

    return {
        "question": question,
        "generated_sql": sql,
        "result": result,
        "execution_time": execution_time
    }