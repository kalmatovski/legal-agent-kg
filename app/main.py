from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.messages import HumanMessage

from app.graph.build_graph import build_graph

app = FastAPI(title="Legal Research Agent")
graph = build_graph()


class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default"


class ChatResponse(BaseModel):
    answer: str
    thread_id: str


def extract_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            block["text"] if isinstance(block, dict) else str(block)
            for block in content
            if isinstance(block, dict) and block.get("type") == "text" or isinstance(block, str)
        )
    return str(content)


@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest) -> ChatResponse:
    config = {"configurable": {"thread_id": request.thread_id}}

    result = graph.invoke(
        {
            "messages": [HumanMessage(content=request.message)],
            "found_articles": [],
            "steps_taken": 0,
        },
        config=config,
    )

    answer = extract_text(result["messages"][-1].content)
    return ChatResponse(answer=answer, thread_id=request.thread_id)