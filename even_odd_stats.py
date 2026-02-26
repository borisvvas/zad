# Сумата на четни, средно аритметично на нечетни числа, въведени от потребителя

def compute_even_sum_and_odd_stats(numbers):
    """Return a tuple: (sum_evens, avg_odds or None, count_evens, count_odds, max_even or None, min_odd or None)."""
    sum_evens = 0
    sum_odds = 0
    count_evens = 0
    count_odds = 0
    max_even = None
    min_odd = None

    for x in numbers:
        if x % 2 == 0:
            sum_evens += x
            count_evens += 1
            if max_even is None or x > max_even:
                max_even = x
        else:
            sum_odds += x
            count_odds += 1
            if min_odd is None or x < min_odd:
                min_odd = x

    avg_odds = (sum_odds / count_odds) if count_odds > 0 else None
    return sum_evens, avg_odds, count_evens, count_odds, max_even, min_odd


if __name__ == '__main__':
    try:
        n = int(input("Въведете колко числа ще въвеждате (n): "))
        if n <= 0:
            print("n трябва да бъде положително цяло число.")
        else:
            numbers = []
            for i in range(1, n+1):
                while True:
                    try:
                        val = int(input(f"Въведете число #{i}: "))
                        numbers.append(val)
                        break
                    except ValueError:
                        print("Моля, въведете валидно цяло число.")

            sum_evens, avg_odds, cnt_evens, cnt_odds, max_even, min_odd = compute_even_sum_and_odd_stats(numbers)
            print(f"Сума на четните числа: {sum_evens}")
            if avg_odds is None:
                print("Няма въведени нечетни числа, средно аритметично няма.")
            else:
                print(f"Средно аритметично на нечетните числа: {avg_odds}")
            print(f"Брой четни числа: {cnt_evens}")
            print(f"Брой нечетни числа: {cnt_odds}")
            if max_even is None:
                print("Няма въведени четни числа, максималното няма.")
            else:
                print(f"Максимално четно число: {max_even}")
            if min_odd is None:
                print("Няма въведени нечетни числа, минимум няма.")
            else:
                print(f"Минимално нечетно число: {min_odd}")
    except ValueError:
        print("Моля, въведете валидно цяло число за n.")
