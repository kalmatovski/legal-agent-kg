from langchain_core.messages import SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import ToolNode

from app.config import GEMINI_API_KEY
from app.graph.state import AgentState
from app.tools.legal_search import search_legal_articles
from app.tools.legal_article import get_legal_article
from app.tools.deadline_calculator import calculate_deadline

tools = [search_legal_articles, get_legal_article, calculate_deadline]

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=GEMINI_API_KEY)
llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = """Ты — юридический ассистент-агент по Гражданскому кодексу Кыргызской Республики.
У тебя есть инструменты для поиска статей, получения полного текста статьи по номеру и расчёта сроков.
Отвечай только на основе текста статей, которые ты реально получил через инструменты — не выдумывай.
Если статья ссылается на другую статью, важную для ответа — сам вызови get_legal_article для неё.
Когда у тебя достаточно информации — дай развёрнутый ответ обычным языком со ссылками на номера статей."""


def agent_node(state: AgentState) -> dict:
    messages = state["messages"]
    if not messages or not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages

    response = llm_with_tools.invoke(messages)
    return {
        "messages": [response],
        "steps_taken": state["steps_taken"] + 1,
    }


tool_node = ToolNode(tools)


def should_continue(state: AgentState) -> str:
    last_message = state["messages"][-1]

    if state["steps_taken"] >= 6:
        return "end"
    if getattr(last_message, "tool_calls", None):
        return "tools"
    return "end"