import time

from fastapi import FastAPI

from agents import build_graph
from database import insert_log
from models import RequestModel, ResponseModel

app = FastAPI()

graph = build_graph()


@app.post(
    "/generate-summary",
    response_model=ResponseModel,
)
async def generate_summary(
    request: RequestModel,
):
    start_time = time.perf_counter()

    result = await graph.ainvoke(
        {
            "topic": request.topic,
            "facts": "",
            "summary": "",
        }
    )

    execution_time = (
        time.perf_counter() - start_time
    )

    await insert_log(
        user_id=request.user_id,
        topic=request.topic,
        facts=result["facts"],
        summary=result["summary"],
        execution_time=execution_time,
    )

    return ResponseModel(
        summary=result["summary"],
        execution_time=execution_time,
    )