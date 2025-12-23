lang = "uk"

if lang == "uk":
    prompt = "Введіть два цілих числа: "
    sum_sq_label = "Сума квадратів:"
    sq_sum_label = "Квадрат суми:"
    result_more_sum_sq = "Сума квадратів більша!"
    result_more_sq_sum = "Квадрат суми більше!"
    result_equal = "Сума квадратів і квадрат суми рівні!"
else:
    prompt = "Enter two integers: "
    sum_sq_label = "Sum of squares:"
    sq_sum_label = "Square of sum:"
    result_more_sum_sq = "Sum of squares is greater!"
    result_more_sq_sum = "Square of sum is greater!"
    result_equal = "Sum of squares and square of sum are equal!"

a, b = map(int, input(prompt).split())

sum_squares = a**2 + b**2
square_sum = (a + b)**2

print(f"{sum_sq_label} {a}^2+{b}^2={sum_squares}")
print(f"{sq_sum_label} ({a}+{b})^2={square_sum}")

if sum_squares > square_sum:
    print(result_more_sum_sq)
elif square_sum > sum_squares:
    print(result_more_sq_sum)
else:
    print(result_equal)
