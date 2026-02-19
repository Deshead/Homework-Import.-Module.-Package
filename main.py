from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

if __name__ == '__main__':

    print(f"Текущая дата и время: {datetime.now()}\n")


    calculate_salary()
    get_employees()

    try:
        import requests
        response = requests.get('https://httpbin.org/get')
        print(f"\nСтатус ответа от httpbin: {response.status_code}")
    except ImportError:
        print("\nПакет 'requests' не установлен. Установите его для дополнительной функциональности.")
    except Exception as e:
        print(f"\nОшибка при запросе: {e}")