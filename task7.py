import random
import matplotlib.pyplot as plt


def simulate_dice_rolls(num_rolls):
    sums_counts = {i: 0 for i in range(2, 13)}
    
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        roll_sum = die1 + die2
        sums_counts[roll_sum] += 1
        
    probabilities = {s: count / num_rolls for s, count in sums_counts.items()}
    return probabilities

def print_results_table(probabilities):
    print("Сума\t| Імовірність (Монте-Карло)")
    print("------------------------------------")
    for s, prob in probabilities.items():
        print(f"{s}\t| {prob:.4f} ({prob*100:.2f}%)")

def plot_results(probabilities):
    sums = list(probabilities.keys())
    probs = list(probabilities.values())
    
    plt.figure(figsize=(10, 6))
    plt.bar(sums, probs, color='skyblue', edgecolor='black')
    
    plt.title('Ймовірності сум при киданні двох кубиків (Метод Монте-Карло)')
    plt.xlabel('Сума')
    plt.ylabel('Імовірність')
    plt.xticks(sums)
    plt.grid(axis='y', linestyle='--')
    
    for i in range(len(sums)):
        plt.text(sums[i], probs[i] + 0.002, f"{probs[i]*100:.2f}%", ha='center')
        
    plt.show()


if __name__ == '__main__':
    num_simulations = 1000000
    
    print(f"Симуляція {num_simulations} кидків двох кубиків...\n")
    
    # Запускаємо симуляцію
    mc_probabilities = simulate_dice_rolls(num_simulations)
    
    # Виводимо результати у вигляді таблиці
    print_results_table(mc_probabilities)
    
    # Візуалізуємо результати
    plot_results(mc_probabilities)
