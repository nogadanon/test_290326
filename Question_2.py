def find_median(numbers: list) -> float:
    numbers.sort()
    if len(numbers) % 2 != 0:
        x = int(len(numbers) / 2 - 0.5)
        return numbers[x]
    else:
        y = int(len(numbers) / 2)
        x = (numbers[y] + numbers[y - 1])
        return float(x / 2)

print(find_median([42]))



