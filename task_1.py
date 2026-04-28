from queue import Queue

requests_queue = Queue()
request_id = 1


def generate_request():
    global request_id

    request = f"Заявка #{request_id}"
    requests_queue.put(request)

    print(f"Нову заявку додано в чергу: {request}")

    request_id += 1


def process_request():
    if not requests_queue.empty():
        request = requests_queue.get()
        print(f"Заявка обробляється: {request}")
    else:
        print("Черга пуста. Немає заявок для обробки.")


def main():
    print("Система обробки заявок")

    while True:
        print("\nОберіть дію:")
        print("1 - створити нову заявку")
        print("2 - обробити заявку")
        print("0 - вийти")

        choice = input("Ваш вибір: ")

        if choice == "1":
            generate_request()
        elif choice == "2":
            process_request()
        elif choice == "0":
            print("Програму завершено.")
            break
        else:
            print("Такого варіанту немає, спробуйте ще раз.")


if __name__ == "__main__":
    main()