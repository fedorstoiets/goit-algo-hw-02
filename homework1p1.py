from queue import Queue
from itertools import count
import random
import time


request_queue = Queue()
request_id_generator = count(1)


def generate_request() -> None:
    request_id = next(request_id_generator)
    request = {
        "id": request_id,
        "client": f"Клієнт {request_id}",
        "problem": random.choice(
            [
                "Проблема з оплатою",
                "Технічна несправність",
                "Повернення товару",
                "Консультація",
            ]
        ),
    }

    request_queue.put(request)
    print(
        f"Створено заявку №{request['id']}: "
        f"{request['client']} — {request['problem']}"
    )


def process_request() -> None:
    if not request_queue.empty():
        request = request_queue.get()

        print(
            f"Обробляється заявка №{request['id']}: "
            f"{request['client']} — {request['problem']}"
        )

        request_queue.task_done()
    else:
        print("Черга заявок порожня.")


def main() -> None:
    print("Система обробки заявок запущена.")
    print("Для завершення програми натисніть Ctrl+C.\n")

    try:
        while True:
            generate_request()

            if random.choice([True, False]):
                process_request()

            print(f"Заявок у черзі: {request_queue.qsize()}\n")
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nРоботу програми завершено користувачем.")


if __name__ == "__main__":
    main()
