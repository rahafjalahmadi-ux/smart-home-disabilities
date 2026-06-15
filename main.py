import tkinter as tk
import random

# ---------- إعداد النافذة ----------
window = tk.Tk()
window.title("نظام ذكي لذوي الهمم")
window.geometry(f"{window.winfo_screenwidth()}x{window.winfo_screenheight()}")
window.configure(bg="#b3e5fc")  # أزرق هادئ

# ---------- فقاعات متحركة ----------
def create_bubble():
    x = random.randint(0, window.winfo_width())
    y = window.winfo_height()
    bubble = tk.Label(window, text="●", font=("Helvetica", random.randint(12, 16)),
                      fg=random.choice(["#ffffff", "#81d4fa", "#e1f5fe"]), bg="#b3e5fc")
    bubble.place(x=x, y=y)

    def move_bubble():
        nonlocal y
        y -= 2
        bubble.place(x=x, y=y)
        if y > -20:
            window.after(100, move_bubble)
        else:
            bubble.destroy()

    move_bubble()

# ---------- تأثير ماء في الأسفل ----------
def create_water_effect():
    for x in range(0, window.winfo_width(), 15):
        wave = tk.Label(window, text="~", font=("Helvetica", 12), fg="#4fc3f7", bg="#b3e5fc")
        wave.place(x=x, y=window.winfo_height() - 30)

# ---------- ترحيب ----------
welcome_label = tk.Label(window, text="أهلاً وسهلاً في النظام الذكي لذوي الهمم",
                         font=("Helvetica", 26, "bold"), fg="#01579b", bg="#b3e5fc")
welcome_label.place(relx=0.5, rely=0.07, anchor="center")

# ---------- مكونات متكررة ----------
def make_status_label(text):
    return tk.Label(window, text=text, bg="#90caf9", fg="black", width=25, height=2,
                    font=("Helvetica", 13), relief="groove", bd=2)

def make_button(text, cmd):
    return tk.Button(window, text=text, command=cmd,
                     font=("Helvetica", 13), relief="flat", bg="#0288d1", fg="white",
                     activebackground="#03a9f4", activeforeground="white", padx=12, pady=6)

# ---------- المصباح ----------
light_on = False
def toggle_light():
    global light_on
    light_on = not light_on
    light_status.config(text=f"المصباح: {'شغّال' if light_on else 'مطفأ'}",
                        bg="#fff176" if light_on else "#90caf9")

light_status = make_status_label("المصباح: مطفأ")
light_status.place(relx=0.25, rely=0.25, anchor="center")

light_btn = make_button("تشغيل / إيقاف المصباح", toggle_light)
light_btn.place(relx=0.25, rely=0.32, anchor="center")

# ---------- المروحة ----------
fan_on = False
def toggle_fan():
    global fan_on
    fan_on = not fan_on
    fan_status.config(text=f"المروحة: {'شغّالة' if fan_on else 'مطفأة'}",
                      bg="#81c784" if fan_on else "#90caf9")

fan_status = make_status_label("المروحة: مطفأة")
fan_status.place(relx=0.75, rely=0.25, anchor="center")

fan_btn = make_button("تشغيل / إيقاف المروحة", toggle_fan)
fan_btn.place(relx=0.75, rely=0.32, anchor="center")

# ---------- المكيف ----------
ac_on = False
ac_speed = "بطيء"
def toggle_ac():
    global ac_on
    ac_on = not ac_on
    ac_status.config(text=f"المكيف: {ac_speed} السرعة" if ac_on else "المكيف: مطفأ",
                     bg="#81c784" if ac_on else "#90caf9")

def change_ac_speed():
    global ac_speed
    speeds = ["بطيء", "متوسط", "عالي"]
    ac_speed = speeds[(speeds.index(ac_speed) + 1) % len(speeds)]
    if ac_on:
        ac_status.config(text=f"المكيف: {ac_speed} السرعة")

ac_status = make_status_label("المكيف: مطفأ")
ac_status.place(relx=0.25, rely=0.47, anchor="center")

ac_btn = make_button("تشغيل / إيقاف المكيف", toggle_ac)
ac_btn.place(relx=0.25, rely=0.54, anchor="center")

ac_speed_btn = make_button("تغيير السرعة", change_ac_speed)
ac_speed_btn.place(relx=0.25, rely=0.61, anchor="center")

# ---------- الستارة ----------
curtain_open = False
def toggle_curtain():
    global curtain_open
    curtain_open = not curtain_open
    curtain_status.config(text=f"الستارة: {'مفتوحة' if curtain_open else 'مغلقة'}",
                          bg="#81c784" if curtain_open else "#90caf9")

curtain_status = make_status_label("الستارة: مغلقة")
curtain_status.place(relx=0.75, rely=0.47, anchor="center")

curtain_btn = make_button("فتح / غلق الستارة", toggle_curtain)
curtain_btn.place(relx=0.75, rely=0.54, anchor="center")

# ---------- تفاعل فقاعات عند الضغط ----------
for btn in [light_btn, fan_btn, ac_btn, ac_speed_btn, curtain_btn]:
    btn.bind("<Button-1>", lambda e: create_bubble())

# ---------- تشغيل التأثيرات ----------
def start_effects():
    create_bubble()
    create_water_effect()
    window.after(5000, start_effects)

start_effects()
window.mainloop()