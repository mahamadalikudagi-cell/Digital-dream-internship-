def check_attendance(t):
    if t < 9.5:
        return "Present"
    elif t <= 10:
        return "Late"
    return "Absent"

t = float(input())
res = check_attendance(t)
print(res)