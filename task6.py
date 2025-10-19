def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories'] / x[1]['cost'], reverse=True)
    
    total_calories = 0
    total_cost = 0
    chosen_items = []
    
    for item_name, properties in sorted_items:
        if total_cost + properties['cost'] <= budget:
            chosen_items.append(item_name)
            total_cost += properties['cost']
            total_calories += properties['calories']
            
    return chosen_items, total_calories, total_cost


def dynamic_programming(items, budget):
    dp = [(0, []) for _ in range(budget + 1)]

    for item_name, properties in items.items():
        cost = properties['cost']
        calories = properties['calories']
        
        for b in range(budget, cost - 1, -1):
            calories_without_item = dp[b][0]
            
            calories_with_item = dp[b - cost][0] + calories
            
            if calories_with_item > calories_without_item:
                new_items_list = dp[b - cost][1] + [item_name]
                dp[b] = (calories_with_item, new_items_list)

    best_choice = dp[budget]
    chosen_items = best_choice[1]
    total_calories = best_choice[0]
    total_cost = sum(items[item]['cost'] for item in chosen_items)
    
    return chosen_items, total_calories, total_cost


if __name__ == '__main__':
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    budget = 100

    print(f"Бюджет: {budget}\n")

    # Виклик жадібного алгоритму
    greedy_items, greedy_calories, greedy_cost = greedy_algorithm(items, budget)
    print("--- Жадібний алгоритм ---")
    print(f"Обрані страви: {greedy_items}")
    print(f"Сумарна калорійність: {greedy_calories}")
    print(f"Сумарна вартість: {greedy_cost}\n")

    # Виклик алгоритму динамічного програмування
    dp_items, dp_calories, dp_cost = dynamic_programming(items, budget)
    print("--- Динамічне програмування ---")
    print(f"Обрані страви: {dp_items}")
    print(f"Сумарна калорійність: {dp_calories}")
    print(f"Сумарна вартість: {dp_cost}")
