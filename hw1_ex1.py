input_numbers = input('Введите целые числа через пробел: ')
try:
    nums = list((map(int, input_numbers.split())))
    neighbors = []
    for i in range(len(nums)):
        neighbor = float('inf')
        diff = float('inf')
        for j in range(len(nums)):
            if j != i:
                if abs(nums[i]-nums[j]) < diff:
                    diff = abs(nums[i]-nums[j])
                    neighbor = nums[j]
                elif abs(nums[i]-nums[j]) == diff:
                    neighbor = min(neighbor, nums[j])
        neighbors.append(neighbor)
    print(*neighbors)
except ValueError:
    print('Ошибка! Можно ввести только целые числа')
