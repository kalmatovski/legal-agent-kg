import requests
from langchain_core.tools import tool

from app.config import LEGAL_RAG_API_URL


@tool
def search_legal_articles(query: str) -> str:
    """Ищет статьи Гражданского кодекса КР, релевантные запросу по смыслу.
    Возвращает короткий список кандидатов (номер, название, глава) — БЕЗ полного текста.
    Используй, когда не знаешь номер конкретной статьи и нужно найти её по теме вопроса.
    После этого вызови get_legal_article, чтобы прочитать полный текст нужных статей."""
    response = requests.post(
        f"{LEGAL_RAG_API_URL}/search",
        json={"query": query, "top_k": 5},
        timeout=15,
    )
    response.raise_for_status()
    articles = response.json()

    if not articles:
        return "По этому запросу ничего не найдено."

    return "\n".join(
        f"Статья {a['number']} — {a['title']} (глава: {a['chapter_title']})"
        for a in articles
    )