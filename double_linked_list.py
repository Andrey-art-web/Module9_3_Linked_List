class Node:
    def __init__(self, data, next_node=None, prev_node=None):
        self.data = data
        self.next_node = next_node
        self.prev_node = prev_node


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head  # работа с текущей головой
            self.head.prev_node = new_node  # работа с текущей головой
        self.head = new_node
        print(f"Теперь в голове узел с данными {self.head.data}")

    def insert_at_tail(self, data):
        new_node = Node(data)
        if self.head is None:
            # return self.insert_at_head(data)
            self.head = new_node
        else:
            self.tail.next_node = new_node
            new_node.prev_node = self.tail
        self.tail = new_node
        print(f"Теперь в хвосте узел с данными {self.tail.data}")

    def remove_from_head(self):
        if self.head is None:
            print("Список пуст")
            return None

        removed_node = self.head
        self.head = self.head.next_node
        if self.head is not None:
            self.head.prev_node = None
        else:
            self.tail = None  # Если список стал пустым
        print(f"Были удалены данные {removed_node.data} из головы списка.")
        if self.head is not None:
            print(f"Теперь голова списка {self.head.data}")
        else:
            print("Список теперь пуст")
        return removed_node.data

    def remove_from_tail(self):
        if self.tail is None:
            print("Список пуст")
            return None

        removed_node = self.tail
        self.tail = self.tail.prev_node
        if self.tail is not None:
            self.tail.next_node = None
        else:
            self.head = None  # Если список стал пустым
        print(f"Были удалены данные {removed_node.data} из хвоста списка.")
        if self.tail is not None:
            print(f"Теперь хвост списка {self.tail.data}")
        else:
            print("Список теперь пуст")
        return removed_node.data

    def print_ll_from_head(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next_node
        print("Список выведен с начала")


class AdvancedLinkedList(LinkedList):

    def print_ll_from_tail(self):
        """Печать списка в обратном порядке от хвоста к голове"""
        current_node = self.tail
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.prev_node
        print("Список выведен с конца")

    def insert_at_index(self, data, index):
        """Добавление элемента по указанному индексу"""
        if index < 0:
            print("Индекс не может быть отрицательным")
            return False

        if index == 0:
            self.insert_at_head(data)
            return True

        current_node = self.head
        current_index = 0

        while current_node is not None and current_index < index - 1:
            current_node = current_node.next_node
            current_index += 1

        if current_node is None:
            # Достигнут конец списка, добавляем в хвост
            self.insert_at_tail(data)
            return True
        else:
            # Вставляем между current_node и current_node.next_node
            new_node = Node(data)
            new_node.next_node = current_node.next_node
            new_node.prev_node = current_node

            if current_node.next_node is not None:
                current_node.next_node.prev_node = new_node
            else:
                self.tail = new_node  # Если вставляем в конец

            current_node.next_node = new_node
            print(f"Узел с данными {data} добавлен на позицию {index}")
            return True

    def remove_node_index(self, index):
        """Удаление элемента по указанному индексу"""
        if self.head is None:
            print("Список пуст")
            return None

        if index < 0:
            print("Индекс не может быть отрицательным")
            return None

        if index == 0:
            return self.remove_from_head()

        current_node = self.head
        current_index = 0

        while current_node is not None and current_index < index:
            current_node = current_node.next_node
            current_index += 1

        if current_node is None:
            print(f"Индекс {index} выходит за пределы списка")
            return None
        else:
            # Удаляем current_node
            if current_node.prev_node is not None:
                current_node.prev_node.next_node = current_node.next_node
            if current_node.next_node is not None:
                current_node.next_node.prev_node = current_node.prev_node
            else:
                self.tail = current_node.prev_node  # Если удаляем хвост

            print(f"Узел с данными {current_node.data} удален с позиции {index}")
            return current_node.data

    def remove_node_data(self, data):
        """Удаление элемента по данным узла"""
        if self.head is None:
            print("Список пуст")
            return False

        current_node = self.head

        while current_node is not None:
            if current_node.data == data:
                # Найден узел для удаления
                if current_node.prev_node is None:
                    # Это голова
                    self.remove_from_head()
                elif current_node.next_node is None:
                    # Это хвост
                    self.remove_from_tail()
                else:
                    # Узел в середине
                    current_node.prev_node.next_node = current_node.next_node
                    current_node.next_node.prev_node = current_node.prev_node
                    print(f"Узел с данными {data} удален из середины списка")
                return True

            current_node = current_node.next_node

        print(f"Узел с данными {data} не найден")
        return False

    def len_ll(self):
        """Узнать длину связанного списка"""
        count = 0
        current_node = self.head

        while current_node is not None:
            count += 1
            current_node = current_node.next_node

        return count

    def contains_from_head(self, data):
        """Проверка на содержание элемента с головы списка"""
        current_node = self.head

        while current_node is not None:
            if current_node.data == data:
                return True
            current_node = current_node.next_node

        return False

    def contains_from_tail(self, data):
        """Проверка на содержание элемента с конца списка"""
        current_node = self.tail

        while current_node is not None:
            if current_node.data == data:
                return True
            current_node = current_node.prev_node

        return False

    def contains_from(self, data, from_head=True):
        """Проверка по выбору с начала или с хвоста"""
        if from_head:
            return self.contains_from_head(data)
        else:
            return self.contains_from_tail(data)


# Демонстрация работы
if __name__ == "__main__":
    print("=== Демонстрация AdvancedLinkedList ===")

    # Создаем расширенный список
    adv_ll = AdvancedLinkedList()

    # Добавляем элементы
    adv_ll.insert_at_head(10)
    adv_ll.insert_at_head(20)
    adv_ll.insert_at_tail(30)
    adv_ll.insert_at_tail(40)

    print("\n--- Печать с головы ---")
    adv_ll.print_ll_from_head()

    print("\n--- Печать с хвоста ---")
    adv_ll.print_ll_from_tail()

    print(f"\n--- Длина списка: {adv_ll.len_ll()} ---")

    print("\n--- Добавление по индексу ---")
    adv_ll.insert_at_index(25, 2)  # Добавляем 25 на позицию 2

    print("\n--- Список после добавления ---")
    adv_ll.print_ll_from_head()

    print("\n--- Проверка содержания ---")
    print(f"Содержит 25 (с головы): {adv_ll.contains_from_head(25)}")
    print(f"Содержит 99 (с хвоста): {adv_ll.contains_from_tail(99)}")
    print(f"Содержит 30 (с хвоста): {adv_ll.contains_from(30, False)}")

    print("\n--- Удаление по индексу ---")
    adv_ll.remove_node_index(1)

    print("\n--- Список после удаления по индексу ---")
    adv_ll.print_ll_from_head()

    print("\n--- Удаление по данным ---")
    adv_ll.remove_node_data(30)

    print("\n--- Финальный список ---")
    adv_ll.print_ll_from_head()
    print(f"Длина финального списка: {adv_ll.len_ll()}")