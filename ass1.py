def check_intern_eligibility(age, perc):
    if age >= 18 and perc >= 60:
        return "Eligible because criteria satisfied"
    return "Not Eligible because criteria not satisfied"

a = int(input())
p = float(input())

res = check_intern_eligibility(a, p)
print(res)