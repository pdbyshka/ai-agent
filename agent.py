import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.tools import tool

load_dotenv()

model = ChatOpenAI(
    model="deepseek/deepseek-v4.1-flash",
    base_url="https://polza.ai/api/v1",
    api_key=os.environ["POLZA_API_KEY"],
    temperature=0,
)

@tool
def get_order_status(order_id: str) -> str:
    """Возвращает статус заказа по его номеру. order_id: номер заказа, например '12345'."""
    orders = {
        "12345": "В пути, ожидается 15 января",
        "67890": "Доставлен 20 декабря",
        "11111": "Обрабатывается на складе",
    }
    return orders.get(order_id, f"Заказ {order_id} не найден")

@tool
def search_catalog(query: str) -> str:
    """Ищет товары в каталоге по запросу. query: поисковый запрос, например 'ноутбук'."""
    catalog = {
        "ноутбук": "Ноутбук X1: 16GB RAM, 512GB SSD, 15.6\", 75000 ₽",
        "мышь": "Мышь Wireless Pro: 4000 DPI, 2500 ₽",
        "клавиатура": "Клавиатура Mechanical: RGB, 5000 ₽",
    }
    for key, value in catalog.items():
        if key in query.lower():
            return value
    return f"По запросу '{query}' ничего не найдено"

@tool
def compare_products(product_a: str, product_b: str) -> str:
    """Сравнивает два товара по характеристикам. product_a, product_b: названия товаров."""
    return f"Сравнение {product_a} и {product_b}: {product_a} дешевле, {product_b} мощнее."

agent = create_agent(
    model=model,
    tools=[get_order_status, search_catalog, compare_products],
    system_prompt="Ты помощник интернет-магазина. Используй инструменты, чтобы отвечать на вопросы.",
)

def ask(question: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    return result["messages"][-1].content

if __name__ == "__main__":
    print("AI-агент запущен. Введите вопрос (exit для выхода):")
    while True:
        q = input("Вы: ").strip()
        if q.lower() in ("exit", "quit"):
            break
        if not q:
            continue
        print(f"AI: {ask(q)}")