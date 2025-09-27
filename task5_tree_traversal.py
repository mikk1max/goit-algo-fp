from task4_heap_visualization import Node, draw_tree


def dfs(root):
    stack = [root]
    visited_order = []
    while stack:
        node = stack.pop()
        visited_order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return visited_order


from collections import deque


def bfs(root):
    queue = deque([root])
    visited_order = []
    while queue:
        node = queue.popleft()
        visited_order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return visited_order


def run_traversal():
    root = Node(10)
    root.left = Node(5)
    root.right = Node(7)
    root.left.left = Node(3)
    root.left.right = Node(2)
    root.right.left = Node(6)

    print("DFS обход:")
    for node in dfs(root):
        print(node.val, end=" ")
    print("\nBFS обход:")
    for node in bfs(root):
        print(node.val, end=" ")

    draw_tree(root)
