import ctypes
import tkinter as tk

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

BG = "#eef2f8"
CARD = "#ffffff"
INK = "#1c2744"
SOFT = "#8a94ab"
BLUE = "#3457d5"
PALE = "#c9d4fb"
RED = "#e0474c"
LINE = "#dbe2ee"
REDS = [RED, "#ef8a8d", "#f6bcbe", "#fbdedf"]

ROWS = {
    "english": ["qwertyuiop", "asdfghjkl", "zxcvbnm"],
    "turkish": ["qwertyuıopğü", "asdfghjklşi", "zxcvbnmöç"],
}

window = tk.Tk()
window.title("typing speed trainer")
s = window.winfo_fpixels("1i") / 96
window.geometry(f"{int(960 * s)}x{int(600 * s)}")
window.resizable(False, False)
c = tk.Canvas(window, bg=BG, highlightthickness=0)
c.pack(fill="both", expand=True)


def box(x1, y1, x2, y2, r, color, tag=""):
    x1, y1, x2, y2, r = [v * s for v in (x1, y1, x2, y2, r)]
    points = [x1 + r, y1, x1 + r, y1, x2 - r, y1, x2 - r, y1, x2, y1,
              x2, y1 + r, x2, y1 + r, x2, y2 - r, x2, y2 - r, x2, y2,
              x2 - r, y2, x2 - r, y2, x1 + r, y2, x1 + r, y2, x1, y2,
              x1, y2 - r, x1, y2 - r, x1, y1 + r, x1, y1 + r, x1, y1]
    c.create_polygon(points, smooth=True, fill=color, tags=tag)


def bar(x1, y1, x2, y2, color):
    c.create_rectangle(x1 * s, y1 * s, x2 * s, y2 * s, fill=color, width=0)


def write(x, y, text, size, color=INK, bold=False, anchor="w", font="Segoe UI", tag=""):
    style = "bold" if bold else "normal"
    return c.create_text(x * s, y * s, text=text, fill=color, anchor=anchor,
                         font=(font, -int(size * s), style), tags=tag)


def button(x, y, w, text, main, tag):
    box(x, y, x + w, y + 44, 12, BLUE if main else CARD, tag)
    write(x + w / 2, y + 22, text, 15, "white" if main else INK, True, "center", tag=tag)


def header(language):
    write(48, 46, "typing speed trainer", 22, INK, True)
    box(730, 28, 912, 64, 12, LINE)
    for name, label, x in [("english", "english", 733), ("turkish", "türkçe", 821)]:
        on = name == language
        box(x, 31, x + 88, 61, 10, CARD if on else LINE, name)
        write(x + 44, 46, label, 14, INK if on else SOFT, on, "center", tag=name)


def keyboard(x, y, size, gap, language, colors):
    for i, row in enumerate(ROWS[language]):
        left = x + [0, 0.45, 1.05][i] * (size + gap)
        for j, key in enumerate(row):
            kx = left + j * (size + gap)
            ky = y + i * (size + gap)
            color = colors.get(key, CARD)
            strong = color in (BLUE, REDS[0], REDS[1])
            box(kx, ky, kx + size, ky + size, 9, color)
            write(kx + size / 2, ky + size / 2, key, size * 0.38,
                  "white" if strong else INK, strong, "center")


def show_typing(text, typed, time=0, wpm=0, accuracy=100, best=0, language="english"):
    c.delete("all")
    header(language)
    stats = [(48, "time", f"{time} s"), (168, "wpm", wpm), (288, "accuracy", f"{accuracy}%")]
    for x, name, value in stats:
        write(x, 98, name, 13, SOFT)
        write(x, 124, value, 26, INK, True)
    write(912, 98, "best", 13, SOFT, anchor="e")
    write(912, 124, f"{best} wpm", 26, BLUE, True, "e")

    box(48, 156, 912, 306, 18, CARD)
    x, y, step, pos = 80, 204, 15.2, 0
    for word in text.split(" "):
        if x + len(word) * step > 880:
            x, y = 80, y + 46
        for letter in word + " ":
            color = SOFT
            if pos < len(typed) and pos < len(text):
                color = INK
                if typed[pos] != letter:
                    color = RED
                    bar(x, y + 17, x + step - 1, y + 19, RED)
            if pos == len(typed):
                bar(x - 1, y - 15, x + 1, y + 16, BLUE)
            write(x, y, letter, 27, color, font="Consolas")
            x += step
            pos += 1
    bar(80, 286, 880, 289, LINE)
    if typed:
        bar(80, 286, 80 + 800 * len(typed) / len(text), 289, BLUE)

    colors = {}
    if len(typed) < len(text):
        colors[text[len(typed)].lower()] = BLUE
    keys = len(ROWS[language][0])
    keyboard((960 - keys * 60 + 8) / 2, 330, 52, 8, language, colors)
    button(330, 530, 150, "new text", True, "new")
    button(492, 530, 138, "history", False, "history")


def show_result(wpm, accuracy, time, best, history, wrong, language="english"):
    c.delete("all")
    header(language)
    box(48, 92, 372, 300, 18, BLUE)
    write(76, 124, "your speed", 14, PALE)
    number = write(74, 184, wpm, 84, "white", True)
    write(c.bbox(number)[2] / s + 8, 206, "wpm", 22, "white")
    stats = [(76, "accuracy", f"{accuracy}%"), (182, "time", f"{time} s"), (276, "best", best)]
    for x, name, value in stats:
        write(x, 246, name, 13, PALE)
        write(x, 270, value, 20, "white", True)

    box(388, 92, 912, 300, 18, CARD)
    write(416, 124, "progress in last 8 tests", 14, SOFT)
    bar(416, 276, 890, 277, LINE)
    points = []
    last = history[-8:]
    if last:
        low = min(last)
        size = max(max(last) - low, 1)
        for i, value in enumerate(last):
            points.append((430 + i * 64, 258 - (value - low) / size * 90))
    if len(points) > 1:
        c.create_line([v * s for p in points for v in p], fill=BLUE, width=3 * s,
                      joinstyle="round", capstyle="round")
    for x, y in points:
        c.create_oval((x - 4) * s, (y - 4) * s, (x + 4) * s, (y + 4) * s,
                      fill=BLUE, outline=CARD, width=2 * s)
    if points:
        write(points[-1][0], points[-1][1] - 16, last[-1], 14, INK, True, "center")

    write(48, 334, "letters you miss most", 16, INK, True)
    top = sorted(wrong.items(), key=lambda item: item[1], reverse=True)[:4]
    colors = {}
    for i, (letter, count) in enumerate(top):
        y = 378 + i * 36
        colors[letter] = REDS[i]
        width = 200 * count / top[0][1]
        write(620, y, "space" if letter == " " else letter, 18, INK, True, font="Consolas")
        box(680, y - 7, 680 + width, y + 7, 5, REDS[i])
        write(690 + width, y, count, 14, SOFT)
    if not top:
        write(620, 378, "no mistakes yet", 15, SOFT)
    if language == "turkish":
        keyboard(48, 358, 40, 6, language, colors)
    else:
        keyboard(48, 358, 44, 7, language, colors)
    button(330, 534, 150, "try again", True, "new")
    button(492, 534, 138, "history", False, "history")


def on_click(name, function):
    c.tag_bind(name, "<Button-1>", lambda event: function())
    c.tag_bind(name, "<Enter>", lambda event: c.config(cursor="hand2"))
    c.tag_bind(name, "<Leave>", lambda event: c.config(cursor=""))
