def calculate_discount(p, ct):
    if ct == "Regular":
        return p * 0.95
    elif ct == "Premium":
        return p * 0.85
    elif ct == "Employee":
        return p * 0.75
    return p

p = float(input())
ct = input()

res = calculate_discount(p, ct)
print(res)