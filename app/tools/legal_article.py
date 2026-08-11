import requests
from langchain_core.tools import tool

from app.config import LEGAL_RAG_API_URL


@tool
def get_legal_article(number: str) -> str:
    """Возвращает ПОЛНЫЙ текст конкретной статьи Гражданского кодекса КР по её номеру.
    Используй, когда уже знаешь номер статьи — либо от search_legal_articles,
    либо потому что текущая статья ссылается на другую (например, 'в соответствии со статьёй 213')."""
    response = requests.get(f"{LEGAL_RAG_API_URL}/articles/{number}", timeout=15)

    if response.status_code == 404:
        return f"Статья {number} не найдена в базе."

    response.raise_for_status()
    article = response.json()
    return f"Статья {article['number']} — {article['title']}\n{article['text']}"