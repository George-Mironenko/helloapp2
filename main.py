import random


def generate_random_list(journal_number: int = 7) -> list:
    """
    Генерирует список случайных чисел по заданию.

    Параметры:
        journal_number (int): Номер по журналу

    Возвращает:
        list: Список случайных чисел

    Формулы:
        - Диапазон: от 5 до (journal_number * 100)
        - Количество элементов: journal_number + 10
    """
    # Вычисляем параметры
    min_value = 5
    max_value = journal_number * 100
    count = journal_number + 10

    # Генерируем список
    result = [random.randint(min_value, max_value) for _ in range(count)]

    return result


if __name__ == "__main__":
    random_list = generate_random_list()

    print(random_list)





