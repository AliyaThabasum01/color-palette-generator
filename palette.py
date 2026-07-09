import random

def generate_palette(count):
    colors = []

    for _ in range(count):
        color = "#{:06X}".format(random.randint(0, 0xFFFFFF))
        colors.append(color)

    return colors
