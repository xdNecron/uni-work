from ib111 import week_00  # noqa
from turtle import forward, backward, left, right, done, speed


# Napište program, který nakreslí „plot“ o délce ‹length› pixelů,
# složený z prken (obdélníků) o šířce ‹plank_width› a výšce
# ‹plank_height›. Přesahuje-li poslední prkno požadovanou délku
# plotu, ořežte jej tak, aby měl plot přesně délku ‹length›.
# Zamyslete se nad rozdělením vykreslování do několika samostatných
# procedur. Při kreslení se vám také může hodit while cyklus.


def draw_plank(width, height):
    for i in range(2):
        forward(width)
        left(90)
        forward(height)
        left(90)
    forward(width)


def fence(length, plank_width, plank_height):

    current_width = plank_width
    width_drawn = 0



    draw_plank(plank_width, plank_height)

def main():
    speed(4)
    fence(140, 40, 100)
    done()


if __name__ == "__main__":
    main()
