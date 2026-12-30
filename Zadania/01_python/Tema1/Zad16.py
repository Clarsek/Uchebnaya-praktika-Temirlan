a = 0
b = 1
c = 0
n = 1
sum = 0
f17 = 0
while n < 16:
    a = b
    b = c
    c = a + b
    print(c)
    sum += c
    n += 1
a = b
b = c
c = a + b
a = b
b = c
c = a + b
f17 = c
print(f"sum = {sum}")
print(f17 - 1)
print(sum == f17-1)