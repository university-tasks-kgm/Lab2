from PIL import Image

WIDTH = 960
HEIGHT = 540

image = Image.new("RGB", (WIDTH, HEIGHT), "white")

with open("DS4.txt", "r") as file:
    for line in file:
        x, y = map(int, line.split())

        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            image.putpixel((x, HEIGHT - 1 - y), (0, 0, 0))

image.save("DS4_result.png")
image.show()

print("Зображення успішно збережено!")
