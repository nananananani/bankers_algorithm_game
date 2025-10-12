import tkinter as tk
from tkinter import messagebox
import random
import pygame

#MAIN WINDOW SETUP
root = tk.Tk()
root.title("🏦 Banker's Algorithm: The Game")
root.geometry("820x620")
root.config(bg="#faf3de")

#GAME MUSIC SETUP
pygame.mixer.init()

try:
    pygame.mixer.music.load("background_music.mp3")
    pygame.mixer.music.play(-1)  # Loop indefinitely
except Exception as e:
    print("Music file not found or error:", e)

#GAME STATE
bank_balls = 8
customers = {"P1": 0, "P2": 0, "P3": 0}
targets = {"P1": random.randint(3, 6), "P2": random.randint(3, 6), "P3": random.randint(3, 6)}
current_request = None
current_process = None

#ROUNDED RECTANGLES
def round_rectangle(x1, y1, x2, y2, radius=25, **kwargs):
    points = [x1+radius, y1,
              x1+radius, y1,
              x2-radius, y1,
              x2-radius, y1,
              x2, y1,
              x2, y1+radius,
              x2, y1+radius,
              x2, y2-radius,
              x2, y2-radius,
              x2, y2,
              x2-radius, y2,
              x2-radius, y2,
              x1+radius, y2,
              x1+radius, y2,
              x1, y2,
              x1, y2-radius,
              x1, y2-radius,
              x1, y1+radius,
              x1, y1+radius,
              x1, y1]
    return canvas.create_polygon(points, **kwargs, smooth=True)

#TITLE BANNER
title_frame = tk.Frame(root, bg="#0c063b", height=70)
title_frame.pack(fill="x")
title_label = tk.Label(
    title_frame, 
    text="🏦 Banker's Algorithm: The Game",
    font=("Times New Roman", 26, "bold"),
    fg="white",
    bg="#0c063b"
)
title_label.pack(pady=10)

#CANVAS
canvas = tk.Canvas(root, width=760, height=320, bg="#faf3de", highlightthickness=0)
canvas.pack(pady=20)

#BANK LABEL
bank_label = tk.Label(
    root,
    text=f"Balls in Bank: {bank_balls}",
    font=("Garamond", 14, "bold"),
    bg="#b3e6b3",
    fg="#0c063b",
    width=20,
    relief="solid",       # Adds border
    bd=2,                # Border thickness
    highlightbackground="#0c063b"  # Border color on some systems
)
bank_label.pack()

#STATUS LABEL
status_label = tk.Label(
    root,
    text="Click 'Start' to Begin",
    font=("Garamond", 13, "bold"),
    bg="#f9d39b",
    fg="#0c063b",
    width=40,
    relief="solid",
    bd=2,
    highlightbackground="#0c063b"
)
status_label.pack(pady=10)

#BUTTONS
button_frame = tk.Frame(root, bg="#faf3de")
button_frame.pack(pady=20)

approve_btn = tk.Button(
    button_frame, text="✅ Approve",
    font=("Garamond", 14, "bold"),
    bg="#b0e0e6", fg="#0c063b",
    width=12, relief="solid", bd=2, highlightbackground="#0c063b"
)
deny_btn = tk.Button(
    button_frame, text="❌ Deny",
    font=("Garamond", 14, "bold"),
    bg="#f7cac9", fg="#0c063b",
    width=12, relief="solid", bd=2, highlightbackground="#0c063b"
)
start_btn = tk.Button(
    root, text="▶ Start",
    font=("Garamond", 14, "bold"),
    bg="#fff2b2", fg="#0c063b",
    width=15, relief="solid", bd=2, highlightbackground="#0c063b"
)

approve_btn.grid(row=0, column=0, padx=10)
deny_btn.grid(row=0, column=1, padx=10)
start_btn.pack()

#DRAW ELEMENTS
bank_x, bank_y = 370, 240
round_rectangle(bank_x-70, bank_y-70, bank_x+70, bank_y+70, radius=25, fill="#ffeeb0", outline="#0c063b", width=2)
canvas.create_text(bank_x, bank_y+90, text="BANK", font=("Garamond", 13, "bold"), fill="#0c063b")

process_positions = {"P1": (150, 110), "P2": (370, 110), "P3": (590, 110)}
process_ball_visuals = {}

for p, (x, y) in process_positions.items():
    round_rectangle(x-50, y-35, x+50, y+35, radius=20, fill="#d7e4ed", outline="#0c063b", width=2)
    canvas.create_text(x, y, text=p, font=("Times New Roman", 15, "bold"), fill="#0c063b")
    process_ball_visuals[p] = []

balls = []

def draw_bank_balls(count):
    canvas.delete("bank_ball")
    for i in range(count):
        x = bank_x - 30 + (i % 5) * 15
        y = bank_y - 20 + (i // 5) * 15
        ball = canvas.create_oval(x, y, x+10, y+10, fill=random.choice(["#6ab0de", "#85d47a", "#f39c12"]), outline="")
        canvas.addtag_withtag("bank_ball", ball)
        balls.append(ball)

def draw_process_balls(process, count):
    for b in process_ball_visuals[process]:
        canvas.delete(b)
    process_ball_visuals[process] = []
    x, y = process_positions[process]
    for i in range(count):
        bx = x - 25 + (i * 12)
        by = y + 45
        ball = canvas.create_oval(bx, by, bx+10, by+10, fill="#f8c471", outline="")
        process_ball_visuals[process].append(ball)

def trigger_deadlock():
    popup = tk.Toplevel(root)
    popup.geometry("400x200")
    popup.title("💥 DEADLOCK!!!")
    popup.config(bg="#eb9f94")
    
    tk.Label(
        popup, text="💥 DEADLOCK!!! 💥",
        font=("Garamond", 24, "bold"),
        bg="#eb9f94",
        fg="#ab1700"
    ).pack(pady=30)
    
    tk.Label(
        popup, text="The system entered an unsafe state!",
        font=("Garamond", 14, "bold"),
        bg="#eb9f94",
        fg="#ab1700"
    ).pack()
    
    tk.Button(
        popup, text="Exit Game",
        font=("Garamond", 12, "bold"),
        bg="#f7cac9",
        fg="#0c063b",
        command=root.destroy,
        relief="solid",      # Thin border
        bd=2,                # Border width
        highlightbackground="#0c063b"  # Border color
    ).pack(pady=15)

def new_request():
    global current_request, current_process
    if all(customers[p] >= targets[p] for p in customers):
        messagebox.showinfo("🏆 Victory!", "All customers served successfully!")
        root.destroy()
        return
    current_process = random.choice(list(customers.keys()))
    needed = targets[current_process] - customers[current_process]
    if needed <= 0:
        return new_request()
    unsafe_chance = random.random()
    if unsafe_chance < 0.4:
        req = random.randint(bank_balls + 1, bank_balls + 3)
    else:
        req = random.randint(1, min(needed, 4))
    current_request = req
    status_label.config(text=f"{current_process} requests {req} ball(s)! 💵", bg="#fff2b2")

def approve():
    global bank_balls
    if current_process is None:
        return
    if current_request > bank_balls:
        trigger_deadlock()
        return
    bank_balls -= current_request
    customers[current_process] += current_request
    draw_bank_balls(bank_balls)
    draw_process_balls(current_process, customers[current_process])
    bank_label.config(text=f"Balls in Bank: {bank_balls}")
    status_label.config(text=f"{current_process} received {current_request} balls.", bg="#b0e0e6")
    if random.random() < 0.3:
        returned = customers[current_process]
        bank_balls += returned
        customers[current_process] = 0
        draw_bank_balls(bank_balls)
        draw_process_balls(current_process, 0)
        bank_label.config(text=f"Balls in Bank: {bank_balls}")
        status_label.config(text=f"{current_process} finished & returned {returned} balls. 💼", bg="#d7e4ed")
    root.after(1500, new_request)

def deny():
    status_label.config(text="Request denied. Bank remains safe.", bg="#d7e4ed")
    root.after(1500, new_request)

def start_game():
    draw_bank_balls(bank_balls)
    new_request()

approve_btn.config(command=approve)
deny_btn.config(command=deny)
start_btn.config(command=start_game)

root.mainloop()
