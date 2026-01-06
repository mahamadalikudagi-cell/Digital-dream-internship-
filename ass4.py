def check_password_strength(p):
    if len(p) < 8:
        return "Weak Password: Less than 8 characters"
    if not any(ch.isdigit() for ch in p):
        return "Weak Password : No digit found"
    if not any(not ch.isalnum() for ch in p):
        return "Weak Password : No special character found"
    return "Strong Password : All conditions satisfied"

p = input()
res = check_password_strength(p)
print(res)