def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(), key=lambda x: x[1]["calories"] / x[1]["cost"], reverse=True
    )
    result = []
    total_cost = 0
    for item, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            result.append(item)
            total_cost += info["cost"]
    return result


def dynamic_programming(items, budget):
    n = len(items)
    names = list(items.keys())
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(budget + 1):
            if items[names[i - 1]]["cost"] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - items[names[i - 1]]["cost"]]
                    + items[names[i - 1]]["calories"],
                )
            else:
                dp[i][w] = dp[i - 1][w]
    w = budget
    selected = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(names[i - 1])
            w -= items[names[i - 1]]["cost"]
    return selected


def run_food_selection():
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }
    budget = int(input("Введіть бюджет: "))
    print("Жадібний алгоритм:", greedy_algorithm(items, budget))
    print("Динамічне програмування:", dynamic_programming(items, budget))
