a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x = a
y = b

while b != 0:
    r = a % b
    a = b
    b = r

gcd = a
lcm = (x * y) // gcd

print("LCM =", lcm)
