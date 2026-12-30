# AI Agent

AI-агент с вызовом инструментов (tool calling). Модель сама решает, какой инструмент вызвать, передаёт параметры и использует результат.

## Инструменты
- `get_order_status(order_id)` — статус заказа по номеру
- `search_catalog(query)` — поиск товаров в каталоге
- `compare_products(product_a, product_b)` — сравнение двух товаров

## Как работает
1. Пользователь задаёт вопрос
2. Модель (DeepSeek V4.1 Flash через Polza.ai) решает, какой инструмент вызвать
3. Инструмент выполняется, результат возвращается модели
4. Модель формирует ответ на основе результата

## Запуск
1. Создайте `.env` с `POLZA_API_KEY=ваш_ключ`
2. `pip install -r requirements.txt`
3. `python agent.py`

## Стек
Python, LangChain, ChatOpenAI (Polza.ai), tool calling