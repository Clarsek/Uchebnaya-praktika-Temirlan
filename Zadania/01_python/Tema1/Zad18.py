sum = 0
a = 1
while a <= 9:
    b = 0
    while b <= 9:
        c = 0
        while c <= 9:
            num = a * 100 + b * 10 + c
            cubes = a * a * a + b * b * b + c * c * c
            if num == cubes:
                print(num)
                sum = sum + num
            c = c + 1
        b = b + 1
    a = a + 1

print("sum =", sum)