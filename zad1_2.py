n = int(input("Въведете колко числа ще въвеждате (n): "))
if n <= 0:
        print("n трябва да бъде положително цяло число.")
else:
        sum_evens = 0
        sum_odds = 0
        count_evens = 0
        count_odds = 0
        max_even = 0
        min_odd = 0
     
        for i in range(1, n+1):
            while True:
                    x = int(input(f"Въведете число #{i}: "))
                    break
            
            if x % 2 == 0:
                sum_evens += x
                count_evens += 1
                if max_even ==0 or x > max_even:
                    max_even = x
            else:
                sum_odds += x
                count_odds += 1
                if min_odd ==0 or x < min_odd:
                    min_odd = x

        avg_odds = (sum_odds / count_odds) if count_odds > 0 else None

        print(f"Сума на четните числа: {sum_evens}")
        if avg_odds ==0:
            print("Няма въведени нечетни числа, средно аритметично няма.")
        else:
            print(f"Средно аритметично на нечетните числа: {avg_odds}")
        print(f"Брой четни числа: {count_evens}")
        print(f"Брой нечетни числа: {count_odds}")
        if max_even ==0:
            print("Няма въведени четни числа, максималното няма.")
        else:
            print(f"Максимално четно число: {max_even}")
        if min_odd ==0:
            print("Няма въведени нечетни числа, минимум няма.")
        else:
            print(f"Минимално нечетно число: {min_odd}")
