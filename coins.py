import time
from functools import wraps

def timing_decorator(func):
    """Декоратор для вимірювання часу виконання функції"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        return result, execution_time
    return wrapper


@timing_decorator
def find_coins_greedy(amount):
    """
    Жадібний алгоритм для видачі решти.
    
    Алгоритм вибирає найбільшу доступну монету на кожному кроці.
    Складність: O(n), де n - кількість номіналів монет
    
    Args:
        amount (int): Сума для видачі
        
    Returns:
        dict: Словник з номіналами монет та їх кількістю
    """
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            if count > 0:
                result[coin] = count
                amount -= coin * count
    
    return result


@timing_decorator
def find_min_coins(amount):
    """
    Динамічне програмування для знаходження мінімальної кількості монет.
    
    Алгоритм знаходить оптимальне рішення, перевіряючи всі можливі комбінації.
    Складність: O(amount * n), де n - кількість номіналів монет
    
    Args:
        amount (int): Сума для видачі
        
    Returns: 
        dict: Словник з номіналами монет та їх кількістю
    """
    coins = [50, 25, 10, 5, 2, 1]
    
    # Ініціалізація масиву для зберігання мінімальної кількості монет
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0
    
    # Масив для зберігання останньої використаної монети
    last_coin = [0] * (amount + 1)
    
    # Заповнення таблиці динамічного програмування
    for i in range(1, amount + 1):
        for coin in coins: 
            if coin <= i and min_coins[i - coin] + 1 < min_coins[i]:
                min_coins[i] = min_coins[i - coin] + 1
                last_coin[i] = coin
    
    # Відновлення рішення
    result = {}
    current = amount
    while current > 0:
        coin = last_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin
    
    return result


def compare_algorithms(test_amounts):
    """
    Порівняння ефективності двох алгоритмів
    
    Args:
        test_amounts (list): Список сум для тестування
    """
    print("=" * 80)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ ВИДАЧІ РЕШТИ")
    print("=" * 80)
    
    for amount in test_amounts:
        print(f"\n{'─' * 80}")
        print(f"Сума: {amount}")
        print(f"{'─' * 80}")
        
        # Жадібний алгоритм
        greedy_result, greedy_time = find_coins_greedy(amount)
        greedy_total = sum(greedy_result. values())
        
        print(f"\n🟢 Жадібний алгоритм:")
        print(f"   Результат: {dict(sorted(greedy_result.items(), reverse=True))}")
        print(f"   Кількість монет: {greedy_total}")
        print(f"   Час виконання:  {greedy_time:.8f} секунд")
        
        # Динамічне програмування
        dp_result, dp_time = find_min_coins(amount)
        dp_total = sum(dp_result. values())
        
        print(f"\n🔵 Динамічне програмування:")
        print(f"   Результат: {dict(sorted(dp_result.items(), reverse=True))}")
        print(f"   Кількість монет: {dp_total}")
        print(f"   Час виконання: {dp_time:.8f} секунд")
        
        # Порівняння
        print(f"\n📊 Порівняння:")
        print(f"   Різниця в кількості монет: {abs(greedy_total - dp_total)}")
        print(f"   Різниця в часі:  {abs(greedy_time - dp_time):.8f} секунд")
        
        if greedy_time < dp_time:
            speedup = dp_time / greedy_time
            print(f"   ⚡ Жадібний алгоритм швидший у {speedup:.2f} разів")
        else:
            speedup = greedy_time / dp_time
            print(f"   ⚡ Динамічне програмування швидше у {speedup:.2f} разів")
    
    print("\n" + "=" * 80)


if __name__ == "__main__": 
    # Тестування з різними сумами
    test_amounts = [113, 50, 99, 1000, 5000, 10000]
    compare_algorithms(test_amounts)
    
    # Додаткові тести для верифікації
    print("\n" + "=" * 80)
    print("ДОДАТКОВІ ТЕСТИ")
    print("=" * 80)
    
    print("\nТест 1: Сума 113")
    result, _ = find_coins_greedy(113)
    print(f"Жадібний:  {result}")
    result, _ = find_min_coins(113)
    print(f"Динамічний: {result}")
    
    print("\nТест 2: Сума 50")
    result, _ = find_coins_greedy(50)
    print(f"Жадібний: {result}")
    result, _ = find_min_coins(50)
    print(f"Динамічний: {result}")
    
    print("\nТест 3: Сума 99")
    result, _ = find_coins_greedy(99)
    print(f"Жадібний: {result}")
    result, _ = find_min_coins(99)
    print(f"Динамічний: {result}")