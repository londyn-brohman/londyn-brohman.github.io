# Draws the game on a web page. It has the same functions as the graphics module
# the game was first written with, but passes the work to player.js.
import asyncio
import screen   # provided by player.js


def css(color):
    # the game uses both names ("white") and [red, green, blue] lists
    if isinstance(color, str):
        return color
    return f"rgb({color[0]},{color[1]},{color[2]})"


async def input(prompt=""):
    return await screen.ask(prompt)


async def input_number(prompt=""):
    while True:
        answer = await input(prompt)
        try:
            return int(answer)
        except ValueError:
            print("Please type a whole number.")


def open_surf(title):
    screen.clear("black")


def fill_surf(red, green, blue):
    screen.clear(css([red, green, blue]))


def draw_line(start, end, color, width):
    screen.line(start[0], start[1], end[0], end[1], css(color), width)


def draw_rect(rect, color, width):
    screen.rect(rect[0], rect[1], rect[2], rect[3], css(color), width)


def draw_text(color, y, text):
    screen.title(css(color), y, text)


def render_smaller_text(color, y, background, padding, text, x, size):
    screen.label(css(color), y, css(background), padding, text, x, size)


def load_smaller_text_font(file_name):
    pass   # the web page loads the font


def read_sprite(file_name):
    return file_name


def blit_image(x, sprite, y):
    screen.image(sprite, x, y)


def display_update():
    pass   # the browser refreshes the picture by itself


async def wait_delay(milliseconds):
    await asyncio.sleep(milliseconds / 1000)


async def hold_surf(tenths):
    await screen.hold(tenths * 100)
