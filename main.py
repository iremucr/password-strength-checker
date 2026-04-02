import tkinter as tk

def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 2
    else:
        return "WEAK"

    if any(char.islower() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in "!@#$%^&*()" for char in password):
        score += 1

    if score <= 3:
        return "WEAK"
    elif score <= 5:
        return "MEDIUM"
    else:
        return "STRONG"

def get_crack_time(password):
    length = len(password)

    if length <= 5:
        return "Tahmini kırılma süresi: birkaç saniye"
    elif length <= 8:
        return "Tahmini kırılma süresi: birkaç dakika / saat"
    elif length <= 12:
        return "Tahmini kırılma süresi: birkaç gün / ay"
    else:
        return "Tahmini kırılma süresi: yıllar"

def analyze_password():
    password = entry.get()
    result = check_password(password)

    result_label.config(text=f"Şifre seviyesi: {result}")
    length_label.config(text=f"Şifre uzunluğu: {len(password)} karakter")
    crack_time_label.config(text=get_crack_time(password))

    if result == "WEAK":
        result_label.config(fg="red")
    elif result == "MEDIUM":
        result_label.config(fg="orange")
    else:
        result_label.config(fg="green")


window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("400x300")

title = tk.Label(window, text="Password Strength Checker", font=("Arial", 14))
title.pack(pady=20)

entry = tk.Entry(window, width=30)
entry.pack(pady=10)

button = tk.Button(window, text="Kontrol Et", command=analyze_password)
button.pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

length_label = tk.Label(window, text="", font=("Arial", 10))
length_label.pack(pady=5)
crack_time_label = tk.Label(window, text="", font=("Arial", 10))
crack_time_label.pack(pady=5)

window.mainloop()