from graphics import Canvas
import random

CANVAS_WIDTH = 600
CANVAS_HEIGHT = 400

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)

    print("Welcome to Fantasy World Generator!")

    time = input("Choose day or night: ").lower()
    style = input("Choose forest or village: ").lower()

    # SKY
    if time == "day":
        draw_day(canvas)
    else:
        draw_night(canvas)

    draw_title(canvas)
    draw_ground(canvas)

    # Mountains
    draw_mountain(canvas, 20, 130, 180)
    draw_mountain(canvas, 180, 100, 220)
    draw_mountain(canvas, 380, 140, 180)

    if style == "forest":
        draw_forest_world(canvas)
    else:
        draw_village_world(canvas)

    print("Your fantasy world has been created!")

# ---------- WORLD TYPES ----------

def draw_forest_world(canvas):

    draw_lake(canvas, 180, 280)

    # More trees
    for x in [40, 110, 180, 250, 320, 500]:
        draw_tree(canvas, x, 230)

    # One house
    draw_house(canvas, 430, 210)
    draw_path(canvas, 465, 280)

    # Character
    draw_character(canvas, 260, 295)

    # Flowers
    for i in range(12):
        x = random.randint(20, 580)
        y = random.randint(320, 380)
        draw_flower(canvas, x, y)

def draw_village_world(canvas):

    # Smaller lake
    draw_lake(canvas, 130, 300)

    # Houses
    draw_house(canvas, 80, 220)
    draw_house(canvas, 260, 220)
    draw_house(canvas, 440, 220)

    # Trees
    for x in [20, 190, 370, 540]:
        draw_tree(canvas, x, 235)

    # Central path
    draw_path(canvas, 300, 280)

    # Characters
    draw_character(canvas, 220, 295)
    draw_character(canvas, 350, 295)

    # Flowers
    for i in range(8):
        x = random.randint(20, 580)
        y = random.randint(330, 380)
        draw_flower(canvas, x, y)

# ---------- DAY/NIGHT ----------

def draw_day(canvas):
    canvas.create_rectangle(
        0, 0, 600, 400,
        "skyblue"
    )

    # Sun
    canvas.create_oval(
        470, 30,
        530, 90,
        "yellow"
    )

    draw_cloud(canvas, 80, 60)
    draw_cloud(canvas, 250, 80)

def draw_night(canvas):
    canvas.create_rectangle(
        0, 0, 600, 400,
        "midnightblue"
    )

    # Moon
    canvas.create_oval(
        470, 30,
        530, 90,
        "lightyellow"
    )

    # Stars
    for i in range(35):
        x = random.randint(0, 600)
        y = random.randint(0, 180)

        canvas.create_oval(
            x, y,
            x + 3, y + 3,
            "white"
        )

# ---------- BASIC SCENE ----------

def draw_title(canvas):
    canvas.create_text(
        300,
        20,
        "",
        "white",
        16
    )

def draw_ground(canvas):
    canvas.create_rectangle(
        0, 300,
        600, 400,
        "forestgreen"
    )

def draw_cloud(canvas, x, y):
    canvas.create_oval(x, y, x+40, y+30, "white")
    canvas.create_oval(x+20, y-10, x+60, y+30, "white")
    canvas.create_oval(x+40, y, x+80, y+30, "white")

def draw_mountain(canvas, x, y, size):

    canvas.create_oval(
        x, y,
        x + size,
        320,
        "gray"
    )

    canvas.create_oval(
        x + size//3,
        y,
        x + size//3 + 40,
        y + 30,
        "white"
    )

def draw_tree(canvas, x, y):

    canvas.create_rectangle(
        x + 12, y + 40,
        x + 28, y + 80,
        "saddlebrown"
    )

    canvas.create_oval(
        x, y,
        x + 40, y + 40,
        "darkgreen"
    )

def draw_house(canvas, x, y):

    canvas.create_rectangle(
        x, y,
        x + 90, y + 70,
        "burlywood"
    )

    canvas.create_oval(
        x - 10, y - 30,
        x + 100, y + 15,
        "firebrick"
    )

    canvas.create_rectangle(
        x + 35, y + 35,
        x + 55, y + 70,
        "brown"
    )

    canvas.create_rectangle(
        x + 10, y + 20,
        x + 25, y + 35,
        "lightblue"
    )

    canvas.create_rectangle(
        x + 65, y + 20,
        x + 80, y + 35,
        "lightblue"
    )

def draw_lake(canvas, x, y):
    canvas.create_oval(
        x, y,
        x + 140, y + 60,
        "deepskyblue"
    )

def draw_path(canvas, x, y):
    canvas.create_oval(
        x - 20, y,
        x + 20, 400,
        "tan"
    )

def draw_flower(canvas, x, y):

    colors = [
        "red",
        "yellow",
        "pink",
        "purple"
    ]

    color = random.choice(colors)

    canvas.create_rectangle(
        x, y,
        x + 2, y + 18,
        "green"
    )

    canvas.create_oval(
        x - 5, y - 5,
        x + 8, y + 8,
        color
    )

def draw_character(canvas, x, y):

    # Head
    canvas.create_oval(
        x, y,
        x + 20, y + 20,
        "peachpuff"
    )

    # Body
    canvas.create_rectangle(
        x + 5, y + 20,
        x + 15, y + 50,
        "green"
    )

    # Legs
    canvas.create_rectangle(
        x + 5, y + 50,
        x + 8, y + 65,
        "black"
    )

    canvas.create_rectangle(
        x + 12, y + 50,
        x + 15, y + 65,
        "black"
    )

if __name__ == '__main__':
    main()