class BubbleSorter:
    def init(self, data):
        self.data = list(data)  # копируем, чтобы не менять исходный список
        self.comparisons = 0  # счётчик сравнений (опционально)
        self.swaps = 0  # счётчик перестановок

    def sort_ascending(self):
        """Сортировка по возрастанию"""
        n = len(self.data)
        print(f"Начальный список: {self.data}")

        for i in range(n - 1):
            swapped = False  # флаг: были ли перестановки на этом проходе?
            print(f"\nПроход {i + 1}:")

            for j in range(0, n - i - 1):
                self.comparisons += 1
                if self.data[j] > self.data[j + 1]:
                    self.data[j], self.data[j + 1] = self.data[j + 1], self.data[j]
                    self.swaps += 1
                    swapped = True
                    print(f"  Перестановка: {self.data} (позиции {j} и {j + 1})")

            if not swapped:
                print("  ❗ Перестановок не было — сортировка завершена досрочно.")
                break
            else:
                print(f"  Текущее состояние: {self.data}")

        print(f"\nОтсортировано по возрастанию: {self.data}")
        print(f"Сравнений: {self.comparisons}, Перестановок: {self.swaps}")

    def sort_descending(self):
        """Сортировка по убыванию"""
        n = len(self.data)
        print(f"Начальный список: {self.data}")

        for i in range(n - 1):
            swapped = False
            print(f"\nПроход {i + 1}:")

            for j in range(0, n - i - 1):
                self.comparisons += 1
                if self.data[j] < self.data[j + 1]:  # обратный знак для убывания
                    self.data[j], self.data[j + 1] = self.data[j + 1], self.data[j]
                    self.swaps += 1
                    swapped = True
                    print(f"  Перестановка: {self.data} (позиции {j} и {j + 1})")

            if not swapped:
                print("  ❗ Перестановок не было — сортировка завершена досрочно.")
                break
            else:
                print(f"  Текущее состояние: {self.data}")

        print(f"\nОтсортировано по убыванию: {self.data}")
        print(f"Сравнений: {self.comparisons}, Перестановок: {self.swaps}")


# Пример использования
if name == "main":
    # Ввод данных пользователем
    try:
        input_str = input("Введите список чисел через пробел: ")
        numbers = list(map(int, input_str.split()))
        if len(numbers) == 0:
            raise ValueError("Список пуст!")
    except ValueError as e:
        print(f"Ошибка ввода: {e}")
        numbers = [5, 2, 9, 1, 5, 6]  # пример по умолчанию
        print(f"Используется тестовый список: {numbers}")

    sorter = BubbleSorter(numbers)

    while True:
        print("\n" + "=" * 40)
        print("Выберите действие:")
        print("1. Сортировка по возрастанию")
        print("2. Сортировка по убыванию")
        print("3. Выход")
        print("=" * 40)

        choice = input("Ваш выбор (1-3): ").strip()

        if choice == '1':
            sorter.sort_ascending()
        elif choice == '2':
            sorter.sort_descending()
        elif choice == '3':
            print("Выход. До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")