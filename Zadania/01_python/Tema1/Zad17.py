nums = [6, 27]
i = 0

while i < len(nums):
    start_n = nums[i]
    n = start_n
    steps = 0
    max_val = n

    while n != 1:
        rem = n % 2
        if rem == 0:
            n = n // 2
        else:
            n = 3 * n + 1

        if n > max_val:
            max_val = n

        steps = steps + 1

    print(f"{start_n}: шагов: {steps}, макс: {max_val}")
    i = i + 1
