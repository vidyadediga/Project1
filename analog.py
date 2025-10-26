import tkinter as ui
import time
import math

window = ui.Tk()
window.geometry("400x400")

def update_clock():
    hours = int(time.strftime("%I"))
    minutes = int(time.strftime("%M"))
    seconds = int(time.strftime("%S"))

    # Second hand
    sec_x = center_x + seconds_hand_len * math.sin(math.radians(seconds * 6))
    sec_y = center_y - seconds_hand_len * math.cos(math.radians(seconds * 6))
    canvas.coords(seconds_hand, center_x, center_y, sec_x, sec_y)

    # Minute hand
    min_x = center_x + minutes_hand_len * math.sin(math.radians(minutes * 6))
    min_y = center_y - minutes_hand_len * math.cos(math.radians(minutes * 6))
    canvas.coords(minutes_hand, center_x, center_y, min_x, min_y)

    # Hour hand
    hr_angle = (hours % 12) * 30 + (minutes / 60) * 30
    hr_x = center_x + hours_hand_len * math.sin(math.radians(hr_angle))
    hr_y = center_y - hours_hand_len * math.cos(math.radians(hr_angle))
    canvas.coords(hours_hand, center_x, center_y, hr_x, hr_y)

    window.after(1000, update_clock)  # update every 1 second

canvas = ui.Canvas(window, width=400, height=400, bg="black")
canvas.pack(expand=True, fill='both')

# background dial image (must be PNG or GIF, not JPG!)
bg = ui.PhotoImage(file=r"C:\Users\Vidya D\Desktop\assignment\dial_400.png")
canvas.create_image(200, 200, image=bg)

# keep a reference so Python doesn’t garbage collect the image
canvas.bg = bg



center_x = 200
center_y = 200
seconds_hand_len = 95
minutes_hand_len = 80
hours_hand_len = 60

# create hands
seconds_hand = canvas.create_line(center_x, center_y,
                                  center_x, center_y - seconds_hand_len,
                                  width=1.5, fill='red')

minutes_hand = canvas.create_line(center_x, center_y,
                                  center_x, center_y - minutes_hand_len,
                                  width=2, fill='white')

hours_hand = canvas.create_line(center_x, center_y,
                                center_x, center_y - hours_hand_len,
                                width=4, fill='white')

update_clock()
window.mainloop()
