from random import *
from  tkinter import *

def status_text():
    global s, score
    if score > 3:
        s = "новичок"
    if score > 9:
        s = "Профисионал"
    if score > 13:
        s = "Защитник королевства"


def end_text():
    canvas.itemconfig(text_id_end, state='normal')
    canvas.itemconfig(npc_id_w, state='hidden')
    canvas.itemconfig(text_mux_end, state='normal')

def mux_go_to_home():
    global mux_vx_w, mux_vy_w
    if canvas.coords(npc_id_w)[0]+mux_vx_w<400:
        x = canvas.coords(npc_id_w)[0]+mux_vx_w
    else:
        x= canvas.coords(npc_id_w)[0]
    y = canvas.coords(npc_id_w)[1]
    canvas.moveto(npc_id_w, x , y)
    if x < 350:
        canvas.after(10, mux_go_to_home)
    else:
        end_text()

def open_window():
    canvas.itemconfig(window_id_yo, state='normal')
    mux_go_to_home()

def spuwn_end():
    if gameower:
        canvas.itemconfig(npc_id_w, state='normal')
    global mux_vx_w, mux_vy_w
    x = 0
    y = 700
    canvas.moveto(npc_id_w, x, y)
    k1 = 1
    k2 = -1
    mux_vx_w, mux_vy_w = k1, k2
    move_to_end()

def move_to_end():
    global mux_vx_w, mux_vy_w
    if canvas.coords(npc_id_w)[0]+mux_vx_w<270:
        x = canvas.coords(npc_id_w)[0]+mux_vx_w
    else:
        x= canvas.coords(npc_id_w)[0]
    y = canvas.coords(npc_id_w)[1]+mux_vy_w
    canvas.moveto(npc_id_w, x , y)
    if y> 350:
        canvas.after(10, move_to_end)
    else:
        open_window()

def show_end():
    canvas.itemconfig(window_id_y, state='normal')
    spuwn_end()


def game_over():
    global gameower
    gameower = True
    animate_frame_end()
    show_end()

def time():
    global  time_m
    time_m -=1
    if time_m <0:
        game_over()

    else:
        update_points()
        canvas.after(1000, time)

def animate_frame(frame=0):
    canvas.itemconfigure(npc_id,image= photos[frame],anchor='nw')
    canvas.after(50 , animate_frame, (frame + 1) % len(photos))

def animate_frame_end(frame=0):
    canvas.itemconfigure(npc_id_w,image= photos[frame],anchor='nw')
    canvas.after(50 , animate_frame_end, (frame + 1) % len(photos))

def mouse_click_down(event):
    canvas.itemconfig(mouse_id, state='hidden')
    canvas.itemconfig(mouse_id_r, state='normal')
    canvas.moveto(mouse_id_r, mouse_x-180 , mouse_y-25)
    if collision_detection(mouse_x-100, mouse_y):
        hit()

def mouse_click_up(event):
    canvas.itemconfig(mouse_id, state='normal')
    canvas.itemconfig(mouse_id_r, state='hidden')



def mouse_motion(event):
    global mouse_x, mouse_y
    mouse_x, mouse_y = event.x, event.y
    canvas.moveto(mouse_id, mouse_x-25, mouse_y-175)
    canvas.moveto(mouse_id_r, mouse_x-180 , mouse_y-25)
    #print(mouse_x, mouse_y)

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
    if abs(mouse_x-x) <100 and abs(mouse_y-y) <100:
        x = randint(x, game_with - npc_with)
        y = randint(y, game_height - npc_height)
    canvas.moveto(npc_id, x, y)
    k1 = choice(koef)
    k2 = choice(koef)
    mux_vx, mux_vy = randint(1 , 5)*k1, randint(1, 5)*k2


def move_to():
    if gameower:
        return
    global mux_vx, mux_vy
    x = canvas.coords(npc_id)[0]+mux_vx
    y = canvas.coords(npc_id)[1]+mux_vy
    if x<0:
        x = 0
        mux_vx = -mux_vx
    if x>game_with-npc_with:
        x = game_with-npc_with
        mux_vx = -mux_vx
    if y <0:
        y = 0
        mux_vy = -mux_vy
    if y>game_height-npc_height:
        y = game_height-npc_height
        mux_vy = -mux_vy
    canvas.moveto(npc_id, x , y)
    canvas.after(10, move_to)


def update_points():
    canvas.itemconfig(text_id, text=f'Время: {time_m} Убито мух: {score}')
    canvas.itemconfig(text_id_end,text=f'Конец игры Убито мух: {score}')
    canvas.itemconfig(text_mux_end, text=f'Твой статус: {s}')

# об. функций
def hit():
    global score
    score += 1
    game_update()
    update_points()
    status_text()
    if time_m ==0 and -1 :
        score -= 1
        canvas.itemconfig(text_id, text=f'Время вышло. Убито мух: {score}')

def collision_detection(x, y):
    position = canvas.coords(npc_id)
    #print(position)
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
koef = [-1,1]
mux_vx , mux_vx_w = 3 , 3
mux_vy , mux_vy_w = 5 , 5
s = "мазила"
gameower = False



# об. создания окна и виджетов
window = Tk()
window.title('МУХА!!!')
window.resizable(width= False, height=False)
canvas = Canvas(window, width=game_with, height=game_height, background='white')
#объекты
window_pictures = PhotoImage(file='кухня.png')
window_id = canvas.create_image(-50, 0, image=window_pictures, anchor='nw')




photos = [PhotoImage(file=f'муха_{i}.png')for i in range(1,3)]
npc_id = canvas.create_image(100,100, image = photos[0],anchor = 'nw')

text_id = canvas.create_text(game_with- 10, 10, fill = 'black', font = 'Times 20 bold', text = f'Время: {time_m} Убито мух: {score}', anchor= NE)

mouse_image = PhotoImage(file='мухабойка.png')
mouse_id = canvas.create_image(0,0,image=mouse_image, anchor=CENTER)
mouse_image_r = PhotoImage(file='мухабойка2.png')
mouse_id_r = canvas.create_image(0,0,image=mouse_image_r, anchor=CENTER)

window_pictures_y = PhotoImage(file='окно.png')
window_id_y = canvas.create_image(-50, 0, image=window_pictures_y, anchor='nw')
window_pictures_yo = PhotoImage(file='открытое-окно.png')
window_id_yo = canvas.create_image(350, 150, image=window_pictures_yo, anchor='nw')
photos_w = [PhotoImage(file=f'муха_{i}.png')for i in range(1,3)]
npc_id_w = canvas.create_image(100,100, image = photos_w[0],anchor = 'nw')
text_id_end = canvas.create_text(game_with - 50 , 20, fill = 'yellow', font = 'Times 40 bold', text = f'Конец игры Убито мух: {score}', anchor= NE)
status_text()
text_mux_end = canvas.create_text(game_with - 40 , 80, fill = 'red', font = 'Times 30 bold', text = f'Статус: {s}', anchor= NE)
canvas.itemconfig(window_id_y, state='hidden')
canvas.itemconfig(mouse_id_r, state='hidden')
canvas.itemconfig(npc_id_w, state='hidden')
canvas.itemconfig(window_id_yo, state='hidden')
canvas.itemconfig(text_id_end, state='hidden')
canvas.itemconfig(text_mux_end, state='hidden')
time()
animate_frame()
move_to()
game_update()

canvas.bind('<ButtonPress>', mouse_click_down)
canvas.bind('<ButtonRelease>', mouse_click_up)
canvas.bind('<Motion>', mouse_motion)
canvas.pack()
window.mainloop()