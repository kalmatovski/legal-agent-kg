from datetime import date
from langchain_core.tools import tool


@tool
def calculate_deadline(start_date: str, years: int) -> str:
    """Считает дату истечения срока, отсчитанного в годах от заданной даты.
    Используй для расчёта сроков исковой давности и похожих сроков.
    start_date — в формате YYYY-MM-DD. years — количество лет срока (например, 3 для общей исковой давности)."""
    try:
        start = date.fromisoformat(start_date)
    except ValueError:
        return f"Не удалось разобрать дату '{start_date}', ожидается формат YYYY-MM-DD."

    try:
        deadline = start.replace(year=start.year + years)
    except ValueError:
        # 29 февраля на невисокосный год — сдвигаем на 28-е
        deadline = start.replace(year=start.year + years, day=28)

    return f"Срок истекает {deadline.isoformat()} (начало отсчёта: {start.isoformat()}, срок: {years} г.)"