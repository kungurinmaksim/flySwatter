from random import *
from tkinter import *


def game_over():
    global gameower
    gameower = True


def time():
    global  time_m
    time_m = time_m -1
    if time_m>0:
        update_points()
        canvas.after(1000,time)
    else:
        game_over()


def animate_frame(frame=0):
    canvas.itemconfigure(npc_id, image=photos[frame], anchor='nw')
    canvas.after(50, animate_frame, (frame + 1) % len(photos))


def mouse_click_down(event):
    canvas.itemconfig(mouse_id, state='hidden')
    canvas.itemconfig(mouse_id_r, state='normal')
    canvas.moveto(mouse_id_r, mouse_x - 180, mouse_y - 25)


def mouse_click_up(event):
    canvas.itemconfig(mouse_id, state='normal')
    canvas.itemconfig(mouse_id_r, state='hidden')


def mouse_motion(event):
    global mouse_x, mouse_y
    mouse_x, mouse_y = event.x, event.y
    canvas.moveto(mouse_id, mouse_x - 25, mouse_y - 175)
    canvas.moveto(mouse_id_r, mouse_x - 180, mouse_y - 25)
    # print(mouse_x, mouse_y)


def game_update():
    spuwn()
    canvas.after(5000, game_update)


def spuwn():
    if gameower:
        canvas.itemconfig(npc_id, state='hidden')
        return
    global mux_vx, mux_vy
    x = randint(1, game_with - npc_with)
    y = randint(1, game_height - npc_height)
    if abs(mouse_x - x) < 100 and abs(mouse_y - y) < 100:
        x = randint(x, game_with - npc_with)
        y = randint(y, game_height - npc_height)
    canvas.moveto(npc_id, x, y)
    k1 = choice(koef)
    k2 = choice(koef)
    mux_vx, mux_vy = randint(1, 5) * k1, randint(1, 5) * k2


def move_to():
    if gameower:
        return
    global mux_vx, mux_vy
    x = canvas.coords(npc_id)[0] + mux_vx
    y = canvas.coords(npc_id)[1] + mux_vy
    if x < 0:
        x = 0
        mux_vx = -mux_vx
    if x > game_with - npc_with:
        x = game_with - npc_with
        mux_vx = -mux_vx
    if y < 0:
        y = 0
        mux_vy = -mux_vy
    if y > game_height - npc_height:
        y = game_height - npc_height
        mux_vy = -mux_vy
    canvas.moveto(npc_id, x, y)
    canvas.after(10, move_to)


def update_points():
    canvas.itemconfig(text_id, text=f'Время: {time_m} Убито мух: {score}')


# об. функций
def hit():
    global score
    score += 1
    game_update()
    update_points()
    if time_m ==0 :
       score -= 1
       canvas.itemconfig(text_id, text=f'Время вышло. Убито мух: {score}')


def collision_detection(x, y):
    position = canvas.coords(npc_id)
    # print(position)
    left = position[0]
    top = position[1]
    right = position[0] + npc_with
    bottom = position[1] + npc_height
    return left < x < right and top < y < bottom


# об. глобальных переменных
game_with = 720
game_height = 720
npc_with = 120
npc_height = 95
score = 0
time_m = 20
mouse_x = mouse_y = 0
koef = [-1, 1]
mux_vx = 3
mux_vy = 5
gameower = False


#
window = Tk()
window.title('МУХА!!!')
window.resizable(width=False, height=False)
canvas = Canvas(window, width=game_with, height=game_height, background='white')
# объекты
window_pictures = PhotoImage(file='кухня.png')
window_id = canvas.create_image(-50, 0, image=window_pictures, anchor='nw')

photos = [PhotoImage(file=f'муха_{i}.png') for i in range(1, 3)]
npc_id = canvas.create_image(100, 100, image=photos[0], anchor='nw')

text_id = canvas.create_text(game_with - 10, 10, fill='black', font='Times 20 bold',
                             text=f'Время: {time_m} Убито мух: {score}', anchor=NE)

mouse_image = PhotoImage(file='мухабойка.png')
mouse_id = canvas.create_image(0, 0, image=mouse_image, anchor=CENTER)

mouse_image_r = PhotoImage(file='мухабойка2.png')
mouse_id_r = canvas.create_image(0, 0, image=mouse_image_r, anchor=CENTER)
canvas.itemconfig(mouse_id_r, state='hidden')
time()
animate_frame()
move_to()
game_update()

canvas.bind('<ButtonPress>', mouse_click_down)
canvas.bind('<ButtonRelease>', mouse_click_up)
canvas.bind('<Motion>', mouse_motion)
canvas.pack()
window.mainloop()