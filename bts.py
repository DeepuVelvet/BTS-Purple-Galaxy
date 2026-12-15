import turtle
import random
import math

# ==============================
# 🌌 BTS PURPLE GALAXY
# ==============================

screen = turtle.Screen()
screen.setup(900, 700)
screen.bgcolor("black")
screen.title("💜 BTS Purple Galaxy")
screen.tracer(0)

# --------------------------------
# ⭐ STAR BACKGROUND
# --------------------------------

stars = turtle.Turtle()
stars.hideturtle()
stars.speed(0)
stars.penup()

star_colors = [
    "white",
    "violet",
    "plum",
    "medium purple",
    "light blue"
]

for i in range(180):
    x = random.randint(-440, 440)
    y = random.randint(-330, 330)

    stars.goto(x, y)

    size = random.choice([1, 2, 2, 3])

    stars.dot(size, random.choice(star_colors))


# --------------------------------
# 🌀 GALAXY
# --------------------------------

galaxy = turtle.Turtle()
galaxy.hideturtle()
galaxy.speed(0)
galaxy.width(2)


# --------------------------------
# 💜 CENTER BTS TEXT
# --------------------------------

text = turtle.Turtle()
text.hideturtle()
text.penup()
text.color("violet")
text.goto(0, -35)

text.write(
    "BTS",
    align="Center",
    font=("Arial", 28, "bold")
)


# --------------------------------
# ✨ CENTER GLOW
# --------------------------------

glow = turtle.Turtle()
glow.hideturtle()
glow.penup()

for size in range(1, 5, -5):
    glow.goto(0, 0)
    glow.dot(size, "purple")


# --------------------------------
# 🌌 DRAW GALAXY FUNCTION
# --------------------------------

def draw_galaxy(rotation):

    galaxy.clear()

    # Several spiral arms
    for arm in range(5):

        galaxy.penup()

        for i in range(150):

            # Distance from center
            radius = i * 2.2

            # Spiral angle
            angle = math.radians(
                i * 8 + rotation + arm * 72
            )

            # Position
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)

            galaxy.goto(x, y)

            # Purple galaxy colors
            if arm % 3 == 0:
                color = "violet"
            elif arm % 3 == 1:
                color = "medium purple"
            else:
                color = "blue violet"

            galaxy.dot(
                random.choice([2, 2, 3, 4]),
                color
            )

    screen.update()


# --------------------------------
# ✨ ANIMATION
# --------------------------------

rotation = 0

def animate():

    global rotation

    draw_galaxy(rotation)

    rotation += 4

    screen.ontimer(animate, 40)


animate()

turtle.done()