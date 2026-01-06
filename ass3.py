def calculate_electricity_bill(u):
    if u <= 100:
        return u * 2
    elif u <= 200:
        return 200 + (u - 100) * 4
    return 600 + (u - 200) * 6

u = int(input())
amt = calculate_electricity_bill(u)
print(amt)