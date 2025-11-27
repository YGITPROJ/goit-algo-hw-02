from queue import Queue
import time
import random

request_queue = Queue()


def generane_request(request_id: int) -> None:
    new_request = f"{request_id}"
    request_queue.put(new_request)
    print(f"отримано заявку №{new_request}")


def process_request() -> None:
    if not request_queue.empty():
        current_request = request_queue.get()
        print(f"обробляється {current_request}")
        time.sleep(1)
        print(f"{current_request} закрито")
    else:
        print("пусто")


def main():
    request_id = 0
    print(
        "Початок роботи системи (Натисніть Enter для початку та Ctrl+C для виходу)..."
    )
    input()
    try:
        while True:
            if random.choice([True, False]):
                request_id += 1
                generane_request(request_id)
                time.sleep(1)
                print("-" * 20)
    except KeyboardInterrupt:
        print("роботу завершено")


if __name__ == "__main__":
    main()
