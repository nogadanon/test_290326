def find_median(numbers: list) -> float:
    '''
    :param numbers: list of numbers
    :return: median of list of numbers
    '''
    numbers.sort()
    if len(numbers) % 2 != 0:
        x = int(len(numbers) / 2 - 0.5)
        return float(numbers[x])
    else:
        y = int(len(numbers) / 2)
        x = (numbers[y] + numbers[y - 1])
        return float(x / 2)

print(find_median([3, 1, 4, 1, 5]))



