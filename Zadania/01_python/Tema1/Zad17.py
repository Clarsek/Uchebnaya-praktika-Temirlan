for start in (6, 27):
    n, steps, biggest = start, 0, start
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
        biggest = max(biggest, n)
    print(f"{start}: шагов {steps}, максимум {biggest}")
