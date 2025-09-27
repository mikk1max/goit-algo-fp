from task1_linked_list import (
    Node,
    reverse_linked_list,
    insertion_sort,
    merge_sorted_lists,
)
from task2_pythagoras_tree import run_tree
from task3_dijkstra import run_dijkstra
from task4_heap_visualization import run_heap_visualization
from task5_tree_traversal import run_traversal
from task6_greedy_dp import run_food_selection
from task7_monte_carlo import run_monte_carlo


def demo_task1():
    # Створюємо перший список
    l1 = Node(3)
    l1.next = Node(1)
    l1.next.next = Node(4)

    # Створюємо другий список
    l2 = Node(2)
    l2.next = Node(5)

    print("Початковий список 1:")
    current = l1
    while current:
        print(current.data, end=" ")
        current = current.next
    print("\nПочатковий список 2:")
    current = l2
    while current:
        print(current.data, end=" ")
        current = current.next

    # Реверс списку 1
    l1 = reverse_linked_list(l1)
    print("\nРеверс списку 1:")
    current = l1
    while current:
        print(current.data, end=" ")
        current = current.next

    # Сортування списків
    l1 = insertion_sort(l1)
    l2 = insertion_sort(l2)
    print("\nСортований список 1:")
    current = l1
    while current:
        print(current.data, end=" ")
        current = current.next
    print("\nСортований список 2:")
    current = l2
    while current:
        print(current.data, end=" ")
        current = current.next

    # Злиття списків
    merged = merge_sorted_lists(l1, l2)
    print("\nОб'єднаний відсортований список:")
    current = merged
    while current:
        print(current.data, end=" ")
        current = current.next
    print()


def main():
    print("Виберіть завдання (1-7):")
    task = int(input())
    if task == 1:
        demo_task1()
    elif task == 2:
        run_tree()
    elif task == 3:
        run_dijkstra()
    elif task == 4:
        run_heap_visualization()
    elif task == 5:
        run_traversal()
    elif task == 6:
        run_food_selection()
    elif task == 7:
        run_monte_carlo()
    else:
        print("Невірний вибір!")


if __name__ == "__main__":
    main()
