primes = []
for number in range(2, 51):
    for divider in range(2, int(number ** 0.5) + 1):
        if number % divider == 0:
            break              # найден делитель: число составное
    else:
        primes.append(number)
print(primes)
print("Количество:", len(primes))
