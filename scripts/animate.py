"""Motion graphics for the book: diagrams, code runs and the banner, as self-contained SVGs.

Used by build.py. Only CSS inside each SVG is used, so everything plays in a GitHub README,
and stays still for people who ask for reduced motion.
"""
import math
import re
import xml.etree.ElementTree as ET
from collections import deque
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from pygments import lex
from pygments.lexers import BashLexer, PythonLexer, TypeScriptLexer, YamlLexer
from pygments.token import Token

ROOT = Path(__file__).resolve().parent.parent
SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
AMBER = "#ffb020"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

# What a reader should expect from each listing: the commands to type and what they print.
# Lines starting with # are notes, not program output. Cloud ids, versions and sizes are examples.
RUNS = {
    1: [("python first_sandbox.py", ["Linux e2b.local 6.1.102 x86_64 GNU/Linux", "Python 3.11.6"])],
    5: [
        ("kubectl apply -f hardened-pod.yaml", ["pod/agent-job created"]),
        ("kubectl describe pod agent-job | grep -A2 Limits", ["    Limits:", "      cpu:     1", "      memory:  1Gi"]),
    ],
    6: [
        ("kubectl apply -f gvisor.yaml", ["runtimeclass.node.k8s.io/gvisor created", "pod/agent-code-runner created"]),
        ("kubectl logs agent-code-runner", ["hello from gVisor"]),
    ],
    7: [("bash firecracker.sh", ["# No output: each call returns HTTP 204 (success).", "# The guest boots in the Firecracker console."])],
    8: [
        ("kubectl apply -f kata-pod.yaml", ["pod/agent-in-vm created"]),
        ("kubectl logs agent-in-vm", ["6.12.28", "# The VM's own kernel, not the node's."]),
    ],
    9: [("bash execute.sh", ['{"status": "Succeeded",', ' "result": {"stdout": "45\\n", "stderr": ""}}'])],
    10: [("python workspace.py", ["# No output: the script prints nothing.", "# data.csv is copied back, the sandbox is gone."])],
    11: [("python egress.py", ["ok"])],
    12: [("python limits.py", ["# No output: the limits apply silently.", "# The command stops after 120 seconds at most."])],
    13: [("python secrets_outside.py", ["# No output: this file only defines open_issue().", "# The token is fetched when your agent calls it."])],
    14: [
        (
            "kubectl apply -f warmpool.yaml",
            [
                "sandboxtemplate.extensions.agents.x-k8s.io/python-tmpl created",
                "sandboxwarmpool.extensions.agents.x-k8s.io/python-sandbox-warmpool created",
                "# Five sandboxes are now kept ready.",
            ],
        )
    ],
    15: [("python lifecycle.py", ["step-1", "# The file survived the pause."])],
    16: [("python interpreter.py", ["6"])],
    17: [
        (
            "python coding_agent.py",
            [
                "README",
                "7fd1a60 Merge pull request #6 from Spaceghost/patch-1",
                "7629413 New line at end of file. --Signed off by ...",
                "553c207 first commit",
            ],
        )
    ],
    18: [("python browser.py", ["Example Domain"])],
    20: [("python long_job.py", ["processing batch 1 of 40"])],
    21: [("python forks.py", ["0 0", "1 0", "2 0", "# fork number, exit code"])],
    22: [
        (
            "python agentcore_code.py",
            ["{..., 'stream': <botocore.eventstream.EventStream>}", "# Loop over result['stream'] to read the table."],
        )
    ],
    23: [("python gke_sandbox.py", ["1024"])],
    24: [
        (
            "bash azure_session.sh",
            ['{"name": "sales.csv", "type": "file", ...}', '{"status": "Succeeded",', ' "result": {"stdout": "(120, 4)\\n", ...}}'],
        )
    ],
    25: [("python three_providers.py", ["e2b", "daytona", "modal"])],
    26: [("npx tsx sandbox.ts", ["42"])],
    27: [
        (
            "kubectl apply -f deny-egress.yaml",
            ["networkpolicy.networking.k8s.io/sandbox-default-deny created", "# Only DNS can leave the namespace now."],
        )
    ],
    29: [
        (
            "python metadata.py",
            [
                "SandboxInfo(..., metadata={'user_id': 'u-42', ...})",
                "[SandboxMetrics(cpu_used_pct=..., mem_used=...)]",
                "i3k9x2m7q1",
            ],
        )
    ],
}


def tag(el):
    return el.tag.split("}")[-1]


def node(name, parent=None, text=None, **attrs):
    el = ET.Element(f"{{{SVG}}}{name}", {k.rstrip("_").replace("_", "-"): str(v) for k, v in attrs.items()})
    el.text = text
    if parent is not None:
        parent.append(el)
    return el


def save(root, path, label):
    """Write one SVG. GitHub blocks scripts and embedded or remote images, so none may be needed."""
    root.set("role", "img")
    root.insert(0, node("title", text=label))
    assert not [e for e in root.iter() if tag(e) in ("image", "script", "foreignObject")]
    for el in root.iter():  # shorten long decimals in drawing data, never in visible text
        for key in ("d", "points", "transform", "x", "y", "width", "height"):
            if key in el.attrib:
                el.set(key, re.sub(r"(\d*\.\d{2})\d+", r"\1", el.get(key)))
    text = ET.tostring(root, encoding="unicode")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


class Outlines:
    """Inter drawn as shapes, so labels look the same on computers without the font."""

    def __init__(self):
        self.font = TTFont(ROOT / "scripts/fonts/inter-latin-600.woff2")
        self.cmap, self.glyphs = self.font.getBestCmap(), self.font.getGlyphSet()
        self.em = self.font["head"].unitsPerEm

    def width(self, text, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in text) * size / self.em

    def draw(self, parent, text, x, y, size, anchor="start", **attrs):
        if any(ord(c) not in self.cmap for c in text):  # a sign the font lacks, such as an arrow
            family = "Inter,Segoe UI,Helvetica,Arial,sans-serif"
            return node("text", parent, text, x=x, y=y, font_size=size, font_weight=600, text_anchor=anchor, font_family=family, **attrs)
        x -= self.width(text, size) * {"start": 0, "middle": 0.5, "end": 1}[anchor]
        k, pen = size / self.em, SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        for c in text:
            glyph = self.glyphs[self.cmap[ord(c)]]
            glyph.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += glyph.width * k
        return node("path", parent, d=pen.getCommands(), **attrs)


# ---------------------------------------------------------------- diagrams

LOOP = 10  # seconds


def pct(t, loop=LOOP):
    return f"{100 * t / loop:.2f}%"


def box_css(name, rect, appear, pulses):
    cx, cy = rect[0] + rect[2] / 2, rect[1] + rect[3] / 2
    hidden, shown = "opacity:0;transform:translateY(16px) scale(.94)", "opacity:1;transform:none"
    frames = [f"0%,{pct(appear)}{{{hidden}}}", f"{pct(appear + 0.45)}{{{shown}}}"]
    for t in pulses:
        frames += [f"{pct(t - 0.05)}{{{shown}}}", f"{pct(t + 0.15)}{{opacity:1;transform:scale(1.06)}}", f"{pct(t + 0.5)}{{{shown}}}"]
    frames += [f"{pct(LOOP - 0.4)}{{{shown}}}", "to{opacity:0;transform:none}"]
    return f".{name}{{transform-origin:{cx:.0f}px {cy:.0f}px;animation-name:{name}}}@keyframes {name}{{{''.join(frames)}}}"


def gap(rect, point):
    x, y, w, h = rect
    return math.hypot(max(x - point[0], 0, point[0] - x - w), max(y - point[1], 0, point[1] - y - h))


def build_diagram(source, target, colour, label, outlines):
    """Boxes build in, then dots follow the arrows and each box pulses when a dot reaches it."""
    old = ET.parse(source).getroot()
    root = node("svg", viewBox=old.get("viewBox"), width=936, height=508)
    tint = "#" + "".join(f"{round(int(colour[i:i + 2], 16) * 0.1 + 255 * 0.9):02x}" for i in (1, 3, 5))
    boxes, arrows, rest = [], [], []
    for el in list(old)[1:]:
        kind = tag(el)
        if kind == "rect" and float(el.get("width")) > 100:
            boxes.append((tuple(float(el.get(k)) for k in ("x", "y", "width", "height")), [el]))
        elif kind == "path":
            arrows.append([el])
        elif kind == "polygon":
            arrows[-1].append(el)
        elif kind == "text" and not el.get("data-w"):
            rest.append(el)
        else:
            boxes[-1][1].append(el)
    assert boxes and rest and all(len(a) == 2 for a in arrows), source.name

    edges = []
    for path, head in arrows:
        numbers = [float(n) for n in re.findall(r"-?\d+\.?\d*", path.get("d"))]
        tip = [float(n) for n in re.findall(r"-?\d+\.?\d*", head.get("points"))][:2]
        near = lambda p: min(range(len(boxes)), key=lambda i: gap(boxes[i][0], p))
        edges.append((near(numbers[:2]), near(tip), f"{path.get('d')}L{tip[0]} {tip[1]}"))
    depth = {i: 0 for i in range(len(boxes)) if i in {a for a, _, _ in edges} - {b for _, b, _ in edges}}
    if edges and not depth:
        depth = {edges[0][0]: 0}
    queue = deque(depth)
    while queue:
        at = queue.popleft()
        for a, b, _ in edges:
            if a == at and b not in depth:
                depth[b] = depth[a] + 1
                queue.append(b)
    step = min(1.3, 5.8 / (1 + max(depth.values(), default=0)))
    start = lambda box: 2.2 + step * depth.get(box, 0)

    css = [
        f"svg{{--acc:{colour};--tint:{tint};--mint:{tint};--blue:{colour};--teal:{colour}}}"
        f".b,.d{{animation:{LOOP}s ease-in-out infinite}}.d{{opacity:0}}" + STILL
    ]
    node("rect", root, width=936, height=508, fill="#fff")
    under, over = node("g", root), node("g", root)
    for i, (path, head) in enumerate(arrows):
        a, b, d = edges[i]
        group = node("g", under, class_=f"b a{i}")
        group.extend((path, head))
        css.append(
            f".a{i}{{animation-name:a{i}}}@keyframes a{i}{{0%,{pct(0.5 + 0.12 * i)}{{opacity:0}}"
            f"{pct(0.9 + 0.12 * i)},{pct(LOOP - 0.4)}{{opacity:1}}to{{opacity:0}}}}"
        )
        t0, t1 = start(a) + 0.1, start(a) + 0.1 + step * 0.75
        css.append(
            f".d{i}{{animation-name:d{i}}}@keyframes d{i}{{0%,{pct(t0)}{{opacity:0;stroke-dashoffset:0}}{pct(t0 + 0.04)}{{opacity:1}}"
            f"{pct(t1 - 0.04)}{{opacity:1}}{pct(t1)},to{{opacity:0;stroke-dashoffset:-100}}}}"
        )
        dot = node("g", under, class_=f"d d{i}", fill="none", stroke_linecap="round")
        for width, stroke in ((22, "#fff"), (15, AMBER)):
            node("path", dot, d=d, pathLength=100, stroke=stroke, stroke_width=width, stroke_dasharray="0.01 300")
    for i, (rect, parts) in enumerate(boxes):
        times = sorted({round(start(a) + 0.1 + step * 0.72, 2) for a, b, _ in edges if b == i} | ({2.0} if depth.get(i) == 0 else set()))
        pulses = [t for k, t in enumerate(times) if not k or t - times[k - 1] > 0.6]
        css.append(box_css(f"b{i}", rect, 0.15 + 0.12 * i, pulses))
        group = node("g", over, class_=f"b b{i}")
        for el in parts:
            if tag(el) == "text":
                size = float(el.get("font-size"))
                room = float(el.get("data-w"))
                size = min(size, size * room / max(1, outlines.width(el.text, size))) if all(ord(c) in outlines.cmap for c in el.text) else size
                outlines.draw(group, el.text, float(el.get("x")), float(el.get("y")), round(size, 2), el.get("text-anchor"), style=el.get("style"))
            else:
                group.append(el)
    for el in rest:
        outlines.draw(root, el.text, float(el.get("x")), float(el.get("y")), float(el.get("font-size")), "middle", fill="#1c2430")
    root.insert(0, node("style", text="".join(css)))
    save(root, target, label)


# ---------------------------------------------------------------- code runs

LEXERS = {".py": PythonLexer, ".yaml": YamlLexer, ".sh": BashLexer, ".ts": TypeScriptLexer}
COLOURS = (
    (Token.Comment, "#8a96b8"),
    (Token.Keyword.Constant, "#ff9e64"),
    (Token.Keyword, "#c792ea"),
    (Token.Literal.String, "#a5d67b"),
    (Token.Literal.Number, "#ff9e64"),
    (Token.Literal.Scalar, "#a5d67b"),
    (Token.Name.Tag, "#7fb0ff"),
    (Token.Name.Function, "#7fb0ff"),
    (Token.Name.Decorator, "#ffcb6b"),
    (Token.Name.Builtin, "#7fd6e8"),
    (Token.Name.Variable, "#ffcb6b"),
)
PLAIN, NOTE, OUT = "#e6e9f2", "#8a96b8", "#7ee2a8"


def coloured_lines(path):
    lines = [[]]
    for kind, value in lex(path.read_text(encoding="utf-8").rstrip(), LEXERS[path.suffix]()):
        colour = next((c for t, c in COLOURS if kind in t), PLAIN)
        for char in value:
            if char == "\n":
                lines.append([])
            else:
                lines[-1].append((char, colour))
    while lines and not lines[-1]:
        lines.pop()
    return lines


def wrap(chars, limit):
    """Break a long line like a terminal does, but after a space or a slash when there is one."""
    rows = []
    while len(chars) > limit:
        cut = next((i for i in range(limit, limit // 2, -1) if chars[i - 1][0] in " /&?"), limit)
        rows.append(chars[:cut])
        chars = [(" ", PLAIN)] * 2 + chars[cut:]
    return rows + [chars]


def draw_row(parent, chars, x, y, size, **attrs):
    """One monospaced row. textLength keeps it inside the card whichever font the reader has."""
    text = "".join(c for c, _ in chars)
    body = text.strip(" ")
    if not body:
        return None
    advance, lead = size * 0.6, len(text) - len(text.lstrip(" "))
    el = node(
        "text", parent, x=round(x + lead * advance, 2), y=y, font_size=size, textLength=round(len(body) * advance, 2),
        lengthAdjust="spacingAndGlyphs", **attrs,
    )
    el.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    run = None
    for char, colour in chars[lead: lead + len(body)]:
        if run is None or run.get("fill") != colour:
            run = node("tspan", el, "", fill=colour)
        run.text += char
    return el


def output_rows(order, limit):
    rows = []
    for command, printed in RUNS[order]:
        rows += [("cmd", r) for r in wrap([("$", AMBER), (" ", PLAIN)] + [(c, PLAIN) for c in command], limit)]
        for line in printed:
            rows += [("out", r) for r in wrap([(c, NOTE if line.startswith("# ") else OUT) for c in line], limit)]
    return rows


def build_run(code, target, order, colour, label):
    """A code window that types itself, then a terminal that shows the result."""
    width, size, leading, pad = 720, 14, 21, 22
    limit = int((width - 2 * pad) / (size * 0.6))
    rows = [r for line in coloured_lines(code) for r in wrap(line, limit)]
    results = output_rows(order, limit)
    split = 44 + 14 + leading * len(rows) + 10
    height = split + 38 + leading * len(results) + 12
    typing = min(6, 0.3 * len(rows))
    loop = round(typing + 1 + 0.45 * len(results) + 8, 1)

    root = node("svg", viewBox=f"0 0 {width} {height}", width=width, height=height, font_family=MONO)
    css = [f".r{{animation:{loop}s linear infinite}}.w{{animation:{loop}s ease-out infinite}}.c{{animation:c 1s steps(2,jump-none) infinite}}@keyframes c{{to{{opacity:0}}}}"]
    node("rect", root, width=width, height=height, rx=12, fill="#141a2e")
    node("path", root, d=f"M0 40V12A12 12 0 0 1 12 0H{width - 12}A12 12 0 0 1 {width} 12V40Z", fill="#0b1020")
    for i, dot in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        node("circle", root, cx=24 + 20 * i, cy=20, r=6, fill=dot)
    draw_row(root, [(c, "#c6cde2") for c in code.name], 92, 25, 14)
    text = node("g", root)
    line_no = 0
    for i, row in enumerate(rows):
        el = draw_row(text, row, pad, 44 + 14 + leading * i + 12, size)
        if el is None:
            continue
        a, b = 0.3 + typing * i / len(rows), 0.3 + typing * (i + 1) / len(rows)
        el.set("class", f"r r{line_no}")
        css.append(
            f".r{line_no}{{animation-name:r{line_no}}}@keyframes r{line_no}{{0%,{pct(a, loop)}{{clip-path:inset(-4px 100% -4px 0)}}"
            f"{pct(b, loop)},98%{{clip-path:inset(-4px -4px -4px 0)}}99%{{opacity:1}}to{{opacity:0;clip-path:inset(-4px -4px -4px 0)}}}}"
        )
        line_no += 1
    begin = 0.3 + typing + 0.3
    panel = node("g", root, class_="w w0")
    css.append(
        f".w0{{animation-name:w0}}@keyframes w0{{0%,{pct(begin, loop)}{{opacity:0;transform:translateY(18px)}}"
        f"{pct(begin + 0.4, loop)},98%{{opacity:1;transform:none}}to{{opacity:0;transform:none}}}}"
    )
    node("path", panel, d=f"M0 {split}H{width}V{height - 12}A12 12 0 0 1 {width - 12} {height}H12A12 12 0 0 1 0 {height - 12}Z", fill="#0b1020")
    node("rect", panel, y=split, width=width, height=3, fill=colour)
    draw_row(panel, [(c, "#c6cde2") for c in "Example output"], pad, split + 24, 12.5)
    for i, (kind, row) in enumerate(results):
        el = draw_row(panel, row, pad, split + 38 + leading * i + 12, size)
        if el is None:
            continue
        t = begin + 0.5 + 0.45 * i
        el.set("class", f"w o{i}")
        css.append(f".o{i}{{animation-name:o{i}}}@keyframes o{i}{{0%,{pct(t, loop)}{{opacity:0}}{pct(t + 0.2, loop)},to{{opacity:1}}}}")
    last = len(results[-1][1])
    node("rect", panel, class_="c", x=pad + last * size * 0.6 + 6, y=split + 38 + leading * (len(results) - 1), width=8, height=15, fill=AMBER)
    css.append(STILL)
    root.insert(0, node("style", text="".join(css)))
    save(root, target, label)


def build_result(target, order, colour, width, height, label):
    """The small panel that slides over a code block on the website's book pages."""
    limit = 60
    rows = output_rows(order, limit)
    size = min(10.5, (width - 24) / (0.6 * max(len(r) for _, r in rows)))
    leading = size * 1.5
    tall = min(height, 26 + leading * len(rows) + 8)
    root = node("svg", viewBox=f"0 0 {width} {height}", width=width, height=height, font_family=MONO)
    css = (
        ".p{animation:p 11s ease-in-out infinite}@keyframes p{0%,22%{transform:translateY(100%);opacity:0}"
        "28%,82%{transform:none;opacity:1}88%,to{transform:translateY(100%);opacity:0}}"
        "@media (prefers-reduced-motion:reduce){.p{animation:none;display:none}}"
    )
    panel = node("g", root, class_="p")
    top = height - tall
    node("path", panel, d=f"M0 {top}H{width}V{height - 7}A7 7 0 0 1 {width - 7} {height}H7A7 7 0 0 1 0 {height - 7}Z", fill="#070b18")
    node("rect", panel, y=top, width=width, height=2.5, fill=colour)
    draw_row(panel, [(c, "#c6cde2") for c in "Example output"], 12, round(top + 16, 2), 9)
    for i, (_, row) in enumerate(rows):
        draw_row(panel, row, 12, round(top + 26 + leading * (i + 0.75), 2), round(size, 2))
    root.insert(0, node("style", text=css))
    save(root, target, label)


# ---------------------------------------------------------------- banner

LAYERS = ("#9b6bff", "#ff5c7c", "#22b8a7", "#ff8a3d", "#4f7bff", "#3ccb6b")


def page_glyphs(page, prefix):
    """The page's own lettering as vector shapes, with ids that stay unique across pages."""
    root = ET.fromstring(page.get_svg_image())
    defs = {e.get("id"): e for e in root.iter() if e.get("id")}
    href = "{http://www.w3.org/1999/xlink}href"
    found = []
    for e in root.iter():
        if tag(e) == "use":
            a, *_, x, y = map(float, re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", e.get("transform")))
            e.attrib.pop("data-text", None)
            name = e.get(href)[1:]
            e.set(href, f"#{prefix}{name}")
            found.append((a, x, y, e, name))
    return defs, found


def build_banner(doc, titles, target, outlines):
    root = node("svg", viewBox="0 0 1280 640", width=1280, height=640)
    fonts, added = node("defs", root), set()

    def lettering(parent, source, prefix, keep):
        defs, glyphs = source
        found = [g for g in glyphs if keep(*g[:3])]
        assert found, f"no lettering for {prefix}"
        for *_, el, name in found:
            parent.append(el)
            if prefix + name not in added:
                added.add(prefix + name)
                shape = defs[name]
                shape.set("id", prefix + name)
                fonts.append(shape)

    slot, cycle = 1.6, 1.6 * len(LAYERS)
    css = (
        "g{transform-box:view-box}.in{animation:in .7s cubic-bezier(.2,.9,.3,1.15) both}"
        "@keyframes in{from{opacity:0;transform:translateY(-70px)}}"
        ".up{animation:up .8s ease-out both}@keyframes up{from{opacity:0;transform:translateY(36px)}}"
        ".side{animation:side .6s ease-out both}@keyframes side{from{opacity:0;transform:translateX(40px)}}"
        f".l{{animation:l {cycle}s ease-in-out infinite}}@keyframes l{{0%,18%,to{{transform:none}}4%,13%{{transform:translateX(-26px)}}}}"
        f".t{{animation:t {cycle}s ease-in-out infinite}}@keyframes t{{0%,18%,to{{transform:none}}4%,13%{{transform:translateX(12px)}}}}"
        f".s{{stroke-dasharray:.01 300;opacity:0;animation:s {cycle}s linear infinite}}"
        "@keyframes s{0%,2%{opacity:0;stroke-dashoffset:0}3%{opacity:1}11%{opacity:1}12%,to{opacity:0;stroke-dashoffset:-100}}"
        # The agent moves around inside its walls and never gets out.
        ".agent{animation:agent 6s ease-in-out infinite}@keyframes agent{0%,to{transform:translate(0,0)}20%{transform:translate(62px,0)}"
        "40%{transform:translate(4px,20px)}60%{transform:translate(-60px,2px)}80%{transform:translate(-4px,-20px)}}"
        ".wall{animation:wall 1.5s ease-in-out infinite}@keyframes wall{50%{stroke-opacity:.45}}"
        ".glow{animation:glow 14s ease-in-out infinite alternate}@keyframes glow{to{transform:translate(620px,-60px)}}" + STILL
    )
    grid = node("pattern", fonts, id="grid", width=36, height=36, patternUnits="userSpaceOnUse")
    node("circle", grid, cx=18, cy=18, r=1.6, fill="#fff", opacity=0.09)
    light = node("radialGradient", fonts, id="light")
    node("stop", light, offset=0, stop_color="#6d5cff", stop_opacity=0.38)
    node("stop", light, offset=1, stop_color="#6d5cff", stop_opacity=0)
    node("rect", root, width=1280, height=640, fill="#080e1c")
    node("circle", root, class_="glow", cx=330, cy=340, r=430, fill="url(#light)")
    node("rect", root, width=1280, height=640, fill="url(#grid)")

    cover = page_glyphs(doc[0], "c")
    outlines.draw(node("g", root, class_="up"), "A VISUAL GUIDE", 66, 156, 23, fill="#9db4ff")
    left = node("g", root, transform="translate(6 62)")
    for i, (low, high) in enumerate(((120, 215), (215, 305), (305, 380))):
        lettering(node("g", left, class_="up", style=f"animation-delay:{0.15 * (i + 1):.2f}s"), cover, "c", lambda s, x, y: s > 40 and low < y < high)
    foot = node("g", root, class_="up", style="animation-delay:.7s")
    outlines.draw(foot, "29 topics. One page, one picture,", 66, 482, 22, fill="#d6def0")
    outlines.draw(foot, "and code you can watch run.", 66, 514, 22, fill="#d6def0")

    right = node("g", root, transform="translate(526 -290)")
    count = len(LAYERS)
    for i in reversed(range(count)):
        y, wait = 400 + 56 * i, f"animation-delay:{2.4 + slot * i:.2f}s"
        drop = node("g", right, class_="in", style=f"animation-delay:{0.12 * (count - 1 - i):.2f}s")
        layer = node("g", drop, class_="l", style=wait)
        for shape, shade in (
            (f"112,{y + 55} 278,{y + 111} 278,{y + 136} 112,{y + 80}", 0.38),
            (f"278,{y + 111} 442,{y + 55} 442,{y + 80} 278,{y + 136}", 0.17),
            (f"277,{y} 442,{y + 55} 278,{y + 111} 112,{y + 55}", 0),
        ):
            node("polygon", layer, points=shape, fill=LAYERS[i])
            if shade:
                node("polygon", layer, points=shape, fill="#000", opacity=shade)
            else:
                node("polygon", layer, points=shape, fill="none", stroke="#0b1020", stroke_width=2.2)
        if i == 0:
            node("polygon", layer, class_="wall", points=f"277,{y + 14} 400,{y + 55} 278,{y + 97} 154,{y + 55}", fill="none", stroke="#fff", stroke_width=4, stroke_linejoin="round")
            agent = node("g", layer, class_="agent")
            node("ellipse", agent, cx=278, cy=y + 60, rx=17, ry=8, fill="#0b1020", opacity=0.35)
            node("circle", agent, cx=278, cy=y + 47, r=13, fill="#fff")
            node("circle", agent, cx=273, cy=y + 45, r=2.4, fill="#4c2fb0")
            node("circle", agent, cx=283, cy=y + 45, r=2.4, fill="#4c2fb0")
        line = node("g", right, class_="side", style=f"animation-delay:{1 + 0.09 * i:.2f}s")
        node("path", line, d=f"M447 {y + 66}H484", stroke=LAYERS[i], stroke_width=2.2)
        node("circle", line, cx=447, cy=y + 66, r=4.5, fill=LAYERS[i])
        node("path", line, class_="s", d=f"M447 {y + 66}H484", pathLength=100, stroke="#fff", stroke_width=11, stroke_linecap="round", style=wait)
        outlines.draw(node("g", line, class_="t", style=wait), titles[i], 494, y + 73, 21, fill="#fff")
    root.insert(0, node("style", text=css))
    save(root, target, "AI Agent Sandboxes in Pictures. 29 topics, one page and one picture each, with code you can watch run.")
