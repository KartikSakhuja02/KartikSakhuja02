"""Build the original SVG panels used by the GitHub profile README."""

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
OUT.mkdir(exist_ok=True)

BG = "#101a28"
PANEL = "#172437"
CARD = "#1e3045"
EDGE = "#35516a"
WHITE = "#f3f7f5"
MUTED = "#b5c9d1"
MINT = "#76dfc4"
GOLD = "#f4bc6a"


class Art:
    def __init__(self, width, height, label):
        self.width, self.height = width, height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label, quote=True)}">',
            '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#101a28"/><stop offset="1" stop-color="#1a3444"/></linearGradient></defs>',
            f'<rect width="{width}" height="{height}" rx="28" fill="url(#bg)"/>',
            f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="27" fill="none" stroke="{EDGE}" stroke-opacity=".7"/>',
        ]

    def add(self, s):
        self.parts.append(s)

    def rect(self, x, y, w, h, fill=CARD, radius=16, stroke=None):
        border = f' stroke="{stroke}"' if stroke else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"{border}/>')

    def text(self, x, y, value, size=24, color=WHITE, weight="400", serif=False, italic=False, anchor=None, tracking=None):
        family = "Georgia, serif" if serif else "Arial, sans-serif"
        extra = (f' text-anchor="{anchor}"' if anchor else "") + (f' letter-spacing="{tracking}"' if tracking else "")
        style = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}"{style}{extra}>{escape(value)}</text>')

    def line(self, x1, y1, x2, y2, color=EDGE, width=2):
        self.add(f'<path d="M{x1} {y1} {x2} {y2}" stroke="{color}" stroke-width="{width}"/>')

    def circle(self, x, y, r, fill, stroke=None, sw=2):
        border = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{border}/>')

    def header(self, title, subtitle):
        self.circle(59, 58, 6, MINT)
        self.text(78, 69, title, 38, WHITE, "700", serif=True)
        self.text(59, 104, subtitle, 22, MUTED)

    def save(self, name):
        self.parts.append("</svg>")
        (OUT / name).write_text("\n".join(self.parts) + "\n", encoding="utf-8")


hero = Art(1200, 390, "Kartik Sakhuja. AI and software builder. An owl watches over a decorative contribution grid.")
hero.text(66, 55, "HELLO, I'M", 18, MINT, "700", tracking="3")
hero.text(64, 139, "Kartik Sakhuja", 68, WHITE, "700", serif=True)
hero.text(67, 190, "Computer Vision  ·  Full-Stack  ·  Cloud", 29, GOLD)
hero.text(67, 231, "I turn research ideas into tools people can use.", 24, MUTED)
hero.text(67, 271, "Pune, India  /  MIT-ADT University", 19, MINT)
hero.circle(1074, 72, 28, GOLD)
hero.circle(1087, 58, 28, "#1a3444")
for row in range(4):
    for col in range(32):
        x, y = 26 + col * 37, 294 + row * 23
        level = (col * 7 + row * 11 + col * row) % 13
        color = MINT if level == 0 else "#4caeaa" if level < 3 else "#284657" if level < 7 else "#1b3040"
        hero.rect(x, y, 28, 17, color, 3)
# An original owl with round glasses, distinct from the reference illustration.
hero.add(f'<path d="M885 297 L889 233 L921 249 Q962 227 1003 249 L1035 233 L1039 297 Q1039 363 962 370 Q885 363 885 297Z" fill="{PANEL}" stroke="{MINT}" stroke-width="5"/>')
hero.add(f'<path d="M900 316 Q890 343 920 354 M1024 316 Q1034 343 1004 354" fill="none" stroke="{MINT}" stroke-width="7" stroke-linecap="round"/>')
for x in (932, 992):
    hero.circle(x, 295, 27, WHITE, EDGE, 3)
    hero.circle(x, 296, 14, GOLD)
    hero.circle(x, 296, 7, BG)
    hero.circle(x + 4, 290, 3, WHITE)
    hero.circle(x, 295, 32, "none", GOLD, 4)
hero.line(964, 294, 960, 294, GOLD, 4)
hero.add(f'<path d="M962 311 l-11 14 11 9 11-9Z" fill="{GOLD}"/>')
hero.save("banner.svg")

impact = Art(1200, 355, "Impact: 10,000 grape images, 92 percent detection accuracy, 30 frames per second on Jetson Orin, first place among more than 100 INNOVATEX teams.")
impact.header("Impact", "A few results from research, engineering, and competition")
impact_data = [
    ("10,000", ["grape images", "trained and evaluated"]),
    ("92%", ["detection accuracy", "in vineyard research"]),
    ("30 FPS", ["edge inference", "on Jetson Orin"]),
    ("1st", ["INNOVATEX 2026", "among 100+ teams"]),
]
for i, (metric, caption) in enumerate(impact_data):
    x = 47 + i * 283
    impact.rect(x, 138, 258, 174, CARD, 18, EDGE)
    impact.rect(x + 19, 158, 34, 5, MINT, 2)
    impact.text(x + 20, 222, metric, 51, GOLD, "700", serif=True)
    impact.text(x + 20, 265, caption[0], 23, WHITE, "700")
    impact.text(x + 20, 292, caption[1], 19, MUTED)
impact.save("impact.svg")

process = Art(1200, 445, "How I build: understand the field problem, design and train, ship to real systems, measure outcomes.")
process.header("How I build", "From a real problem to something that works outside a notebook")
process.rect(50, 127, 1100, 75, "#22394a", 13)
process.text(74, 174, "“A model matters most when it survives the real world.”", 31, WHITE, serif=True, italic=True)
steps = [
    ("01", "Understand", ["Start with the use case,", "constraints, and data."]),
    ("02", "Build", ["Train models and design", "the software around them."]),
    ("03", "Deploy", ["Move from prototype to", "edge, cloud, or product."]),
    ("04", "Measure", ["Test accuracy, latency,", "and practical impact."]),
]
for i, (num, title, lines) in enumerate(steps):
    x = 49 + i * 283
    process.rect(x, 230, 258, 170, CARD, 17, EDGE)
    process.circle(x + 39, 266, 20, MINT)
    process.text(x + 39, 273, num, 17, BG, "700", anchor="middle")
    process.text(x + 21, 314, title, 27, WHITE, "700", serif=True)
    process.text(x + 21, 348, lines[0], 19, MUTED)
    process.text(x + 21, 373, lines[1], 19, MUTED)
process.save("process.svg")

projects = Art(1200, 535, "Selected AI projects: AlignNova placement platform, YoJa yoga pose correction, license plate detection, and sign language detection.")
projects.header("Selected work", "A few things I have built across AI and software")
project_data = [
    ("AlignNova", "FULL-STACK + RAG", ["Placement portal with student and admin", "flows, analytics, and document RAG."], "FastAPI · React · PostgreSQL"),
    ("YoJa", "COMPUTER VISION", ["Yoga pose detection and correction", "with a posture evaluation backend."], "FastAPI · MediaPipe · OpenCV"),
    ("License plate detection", "COMPUTER VISION", ["A vision pipeline for plate detection,", "tracking, and OCR."], "YOLO · Python · OCR"),
    ("Sign language detection", "DEEP LEARNING", ["Exploring sign recognition with", "computer vision and CNN models."], "Python · OpenCV · CNN"),
]
for i, (name, tag, desc, stack) in enumerate(project_data):
    x = 49 + (i % 2) * 565
    y = 130 + (i // 2) * 185
    projects.rect(x, y, 537, 164, CARD, 18, EDGE)
    projects.rect(x + 20, y + 18, 188, 29, "#294a55", 14)
    projects.text(x + 32, y + 39, tag, 15, MINT, "700", tracking="1")
    projects.text(x + 21, y + 85, name, 30, WHITE, "700", serif=True)
    projects.text(x + 21, y + 113, desc[0], 19, MUTED)
    projects.text(x + 21, y + 137, desc[1], 19, MUTED)
    projects.text(x + 510, y + 42, "↗", 29, GOLD, anchor="end")
projects.save("projects.svg")

timeline = Art(1200, 450, "Experience timeline: B.Tech Computer Science at MIT-ADT from 2023 to 2027; flight computer internship at High Dynamics in 2025; AI R and D internship at ICAR NRCG from 2025 to 2026; INNOVATEX winner in 2026.")
timeline.header("The journey so far", "A path through hardware, AI research, and working products")
timeline.add(f'<path d="M80 285 C240 310 260 235 390 259 S575 340 685 270 S885 210 1110 244" fill="none" stroke="{MINT}" stroke-width="4"/>')
nodes = [(125, 291), (404, 262), (692, 266), (1000, 235)]
for x, y in nodes:
    timeline.circle(x, y, 11, BG, GOLD, 4)
    timeline.circle(x, y, 4, MINT)
timeline.text(66, 154, "2023 → 2027", 21, MINT, "700")
timeline.text(66, 190, "B.Tech, Computer Science", 25, WHITE, "700", serif=True)
timeline.text(66, 218, "MIT-ADT University", 19, MUTED)
timeline.line(125, 229, 125, 274, EDGE, 2)
timeline.line(404, 279, 404, 332, EDGE, 2)
timeline.text(320, 363, "JAN → JUL 2025", 20, MINT, "700")
timeline.text(320, 394, "Flight Computer Intern", 23, WHITE, "700", serif=True)
timeline.text(320, 420, "High Dynamics · UAV / IoT", 18, MUTED)
timeline.line(692, 168, 692, 249, EDGE, 2)
timeline.text(619, 153, "APR 2025 → MAY 2026", 20, MINT, "700")
timeline.text(619, 187, "AI R&D Intern", 25, WHITE, "700", serif=True)
timeline.text(619, 214, "ICAR-NRCG · Vineyard AI", 19, MUTED)
timeline.line(1000, 251, 1000, 326, EDGE, 2)
timeline.text(909, 362, "2026", 20, MINT, "700")
timeline.text(909, 394, "INNOVATEX winner", 24, WHITE, "700", serif=True)
timeline.text(909, 420, "Solo · 100+ teams", 18, MUTED)
timeline.save("timeline.svg")

connect = Art(1200, 190, "Let's build something useful together. Connect with Kartik on LinkedIn or explore his GitHub projects.")
connect.text(54, 84, "Let's build something useful.", 46, WHITE, "700", serif=True)
connect.text(57, 126, "AI research, product engineering, and thoughtful collaboration.", 23, MUTED)
connect.circle(1060, 95, 48, "#294a55", GOLD, 3)
connect.text(1060, 108, "↗", 50, GOLD, anchor="middle")
connect.save("connect.svg")
