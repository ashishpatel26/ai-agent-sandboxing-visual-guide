# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf", "fonttools[woff]", "pygments"]
# ///
"""Rebuild diagrams/*.svg, images/, parts/, interview-questions.md, site/book.js and the generated README sections.

Sources: book/ (PDF), content/, diagrams/still/ and code/.
Run from anywhere:  uv run scripts/build.py
"""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import unquote

import pymupdf

import animate

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "book/AI-Agent-Sandboxes-in-Pictures-Lab-Edition.pdf"
WIDTH = 1080  # exported page width in pixels
LABELS = ("Think of it", "Why it helps", "Watch out")
PART_LINES = (
    "What a sandbox is, what it protects you from, and how to pick one.",
    "The walls: containers, gVisor, microVMs and full VMs.",
    "Files, network, limits, secrets, snapshots and sessions.",
    "Code, shells, browsers, desktops and long jobs.",
    "AWS, Google, Azure, E2B, Daytona, Modal, Vercel and Kubernetes.",
    "Contain prompt injection, and know what every sandbox did.",
)


def slug(text):
    """Same rule GitHub uses for heading anchors."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def read_topic(path):
    text = path.read_text(encoding="utf-8")
    find = lambda pattern: re.search(pattern, text, re.M | re.S)[1].strip()
    code = re.search(r"^File: \[`(.+?)`\]", text, re.M)
    topic = {
        "id": path.stem,
        "title": find(r'^title: "(.+?)"$'),
        "part": find(r'^part: "Part \d+: (.+?)"$'),
        "order": int(find(r"^order: (\d+)$")),
        "line": find(r"^\*([^*\n]+)\*$"),
        "simple": find(r"\*\*In simple words:\*\* ([^\n]+)"),
        "example": find(r"\*\*Example:\*\* ([^\n]+)"),
        "question": find(r"## Interview question\s+\*\*(.+?)\*\*"),
        "answer": find(r"## Interview question\s+\*\*.+?\*\*\s+(.+?)\n---"),
        "code": code and ROOT / code[1],
    }
    return topic | {label: find(rf"^\*\*{label}:\*\* ([^\n]+)") for label in LABELS}


def percent(rect, page):
    w, h = page.rect.width, page.rect.height
    return [round(100 * v, 2) for v in (rect.x0 / w, rect.y0 / h, rect.width / w, rect.height / h)]


def save_png(page, path, clip=None):
    zoom = WIDTH / page.rect.width
    path.parent.mkdir(parents=True, exist_ok=True)
    page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip).save(path)


def clean_part_page(page):
    """The PDF stacks all topic numbers of a part on one spot. Draw the page without them."""
    numbers = [
        s["origin"] for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"]
        if re.fullmatch(r"\d\d", s["text"].strip()) and s["size"] > 25
    ]
    root = animate.ET.fromstring(page.get_svg_image())
    dropped = 0
    for parent in list(root.iter()):
        for el in list(parent):
            if animate.tag(el) == "use" and el.get("transform"):
                a, *_, x, y = map(float, re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", el.get("transform")))
                if a > 25 and any(abs(y - oy) < 2 and -2 < x - ox < 45 for ox, oy in numbers):
                    parent.remove(el)
                    dropped += 1
    assert dropped >= 2 * len(numbers) > 0, f"page {page.number + 1}: {dropped} of {numbers}"
    return pymupdf.open(stream=animate.ET.tostring(root), filetype="svg")[0]


def boxes(page, test):
    found = [d["rect"] for d in page.get_drawings() if test(d["rect"])]
    return sorted(found, key=lambda r: (round(r.y0), r.x0))


def build_site(doc, parts):
    """Page list, texts, links and motion overlays for the website reader (index.html)."""
    pages, starts, colours = [], [], []
    topics = iter(t for p in parts for t in p)
    for page in doc:
        n = page.number + 1
        lines = [l.strip() for l in page.get_text().split("\n") if l.strip()]
        entry = {"links": []}
        image = f"images/pages/{n:03d}.png"
        if n == 1:
            save_png(page, ROOT / image)
            entry |= {"img": image, "title": "Cover", "alt": " ".join(lines)}
        elif lines[0].startswith("P A R T"):
            part = parts[len(starts)]
            assert lines[1] == part[0]["part"]
            save_png(clean_part_page(page), ROOT / image)
            starts.append(n)
            colours.append("#%02x%02x%02x" % page.get_pixmap(clip=pymupdf.Rect(10, 900, 14, 904)).pixel(1, 1))
            pills = boxes(page, lambda r: 350 < r.width < 365 and 40 < r.height < 100)
            unique = list({(round(r.x0), round(r.y0)): r for r in pills}.values())
            assert len(unique) == len(part), f"page {n}: {len(unique)} pills"
            entry["links"] = [percent(r, page) + [n + 1 + i] for i, r in enumerate(unique)]
            entry |= {"img": image, "title": lines[1], "alt": " ".join([lines[1], *(t["title"] for t in part)])}
        else:
            t = next(topics)
            assert lines[1] == t["title"], (lines[:3], t["title"])
            t["page"] = n
            save_png(page, ROOT / image)
            panel = max(boxes(page, lambda r: 700 < r.width < 740 and 380 < r.height < 410), key=lambda r: r.y0)
            entry |= {"img": image, "title": t["title"], "line": t["line"], "text": [t[k] for k in LABELS]}
            entry["alt"] = f"{t['title']}. {t['line']} {t['simple']} " + " ".join(f"{k}: {t[k]}" for k in LABELS)
            inner = pymupdf.Rect(panel.x0 + 4.3, panel.y0 + 3, panel.x0 + 4.3 + 717, panel.y0 + 3 + 389)
            entry["motion"] = {"img": f"diagrams/{t['id']}.svg", "box": percent(inner, page)}
            if t["code"]:
                block = max(boxes(page, lambda r: 380 < r.width < 390 and r.height > 150 and r.y0 > 600), key=lambda r: r.height)
                result = f"images/results/{t['id']}.svg"
                animate.build_result(
                    ROOT / result, t["order"], t["colour"], round(block.width), round(block.height), f"Example output of {t['code'].name}"
                )
                spoken = " ".join(f"{command} prints: {' '.join(out)}." for command, out in animate.RUNS[t["order"]])
                entry["run"] = {
                    "img": f"images/runs/{t['id']}.svg", "result": result, "box": percent(block, page),
                    "file": t["code"].relative_to(ROOT).as_posix(), "alt": spoken,
                }
                entry["alt"] += f" Code: {t['code'].name}"
        pages.append(entry)
    assert next(topics, None) is None and len(starts) == len(parts)
    ends = [s - 1 for s in starts[1:]] + [len(doc)]
    book = {
        "pages": pages,
        "parts": [{"title": p[0]["part"], "page": a, "end": b, "color": c} for p, a, b, c in zip(parts, starts, ends, colours)],
        "extras": [],
    }
    for page in pages:
        for path in [page["img"], page.get("motion", {}).get("img"), page.get("run", {}).get("img"), page.get("run", {}).get("result")]:
            assert not path or (ROOT / path).exists(), path
    write(ROOT / "site/book.js", "const BOOK = " + json.dumps(book, ensure_ascii=False, separators=(",", ":")) + ";")


def part_file(n, part):
    return f"{n}-{slug(part[0]['part'])}.md"


def build_part(n, parts, files):
    part, nav = parts[n - 1], ["[Home](../README.md)"]
    if n > 1:
        nav.insert(0, f"[← Part {n - 1}: {parts[n - 2][0]['part']}]({files[n - 2]})")
    if n < len(parts):
        nav.append(f"[Part {n + 1}: {parts[n][0]['part']} →]({files[n]})")
    nav = " · ".join(nav)
    md = [f"# Part {n}: {part[0]['part']}", PART_LINES[n - 1], f'<img src="../images/parts/{files[n - 1][:-3]}.png" width="100%" alt="">', nav]
    md.append("\n".join(f"- [{t['title']}](#{slug(t['title'])})" for t in part))
    for t in part:
        md += [
            "---",
            f"## {t['title']}",
            t["line"],
            f'<img src="../diagrams/{t["id"]}.svg" width="720" alt="{escape(t["title"] + ": " + t["line"])}">',
            f"**In simple words:** {t['simple']}",
            f"**Example:** {t['example']}",
            "\n".join(f"- **{label}:** {t[label]}" for label in LABELS),
        ]
        if t["code"]:
            code = t["code"]
            language = {".py": "python", ".yaml": "yaml", ".sh": "bash", ".ts": "typescript"}[code.suffix]
            md += [
                f'<img src="../images/runs/{t["id"]}.svg" width="720" alt="{escape(code.name)} running, with example output">',
                f"<details>\n<summary>Copy the code: {code.name}</summary>\n\n```{language}\n{code.read_text(encoding='utf-8').rstrip()}\n```\n\n</details>",
            ]
        md.append(f"[Key facts, steps, tips and mistakes →](../content/{t['id']}.md)")
    md += ["---", nav]
    write(ROOT / "parts" / files[n - 1], "\n\n".join(md))


def readme_topics(parts, files):
    out = []
    for n, part in enumerate(parts, 1):
        rows = "\n".join(f"| {t['order']} | [{t['title']}](parts/{files[n - 1]}#{slug(t['title'])}) | {t['line']} |" for t in part)
        out.append(
            f"<details>\n<summary><b>Part {n}: {part[0]['part']}</b> · {len(part)} topics · {PART_LINES[n - 1]}</summary>\n\n"
            f"[Read Part {n} →](parts/{files[n - 1]})\n\n| # | Topic | In one line |\n|--:|---|---|\n{rows}\n\n</details>"
        )
    return "\n\n".join(out)


def readme_runs(parts, files):
    """One table per part: the topic on the left, its code typing and printing on the right."""
    out = []
    for n, part in enumerate(parts, 1):
        rows = []
        for t in (t for t in part if t["code"]):
            path = t["code"].relative_to(ROOT).as_posix()
            commands = "<br>".join(f"<code>{escape(command)}</code>" for command, _ in animate.RUNS[t["order"]])
            rows.append(
                f'  <tr>\n    <td width="28%" valign="top"><b>{t["order"]}. <a href="parts/{files[n - 1]}#{slug(t["title"])}">{escape(t["title"])}</a></b>'
                f'<br><br>{escape(t["line"])}<br><br>{commands}<br><br><a href="{path}">Open {t["code"].name}</a></td>\n'
                f'    <td width="72%"><a href="{path}"><img src="images/runs/{t["id"]}.svg" width="100%" '
                f'alt="{escape(t["code"].name)} typed out line by line, followed by its example output"></a></td>\n  </tr>'
            )
        skipped = [f"[{t['title']}](parts/{files[n - 1]}#{slug(t['title'])})" for t in part if not t["code"]]
        note = f"\n\nNo code, but a checklist: {', '.join(skipped)}." if skipped else ""
        out.append(
            f"### Part {n}: {part[0]['part']}\n\n<table>\n  <tr><th>Topic</th><th>Code and what it prints</th></tr>\n" + "\n".join(rows) + f"\n</table>{note}"
        )
    return "\n\n".join(out)


def fill(text, name, body):
    text, hits = re.subn(rf"(<!-- {name}:start -->).*(<!-- {name}:end -->)", lambda m: f"{m[1]}\n\n{body}\n\n{m[2]}", text, flags=re.S)
    assert hits == 1, f"README.md needs one pair of {name}:start / {name}:end markers"
    return text


def main():
    doc = pymupdf.open(PDF)
    topics = sorted((read_topic(p) for p in (ROOT / "content").glob("*.md")), key=lambda t: t["order"])
    parts = []
    for t in topics:
        if not parts or parts[-1][0]["part"] != t["part"]:
            parts.append([])
        parts[-1].append(t)
    counts = (len(parts), len(topics), sum(bool(t["code"]) for t in topics))
    assert counts == (6, 29, 24), counts
    assert {t["order"] for t in topics if t["code"]} == set(animate.RUNS)
    files = [part_file(n, p) for n, p in enumerate(parts, 1)]

    outlines, at = animate.Outlines(), 1
    for n, part in enumerate(parts):
        page = doc[at]
        colour = "#%02x%02x%02x" % page.get_pixmap(clip=pymupdf.Rect(10, 900, 14, 904)).pixel(1, 1)
        save_png(page, ROOT / f"images/parts/{files[n][:-3]}.png", clip=pymupdf.Rect(0, 0, 810, 240))
        for t in part:
            t["colour"] = colour
            animate.build_diagram(
                ROOT / f"diagrams/still/{t['id']}.svg", ROOT / f"diagrams/{t['id']}.svg", colour, f"{t['title']}: {t['line']}", outlines
            )
            if t["code"]:
                animate.build_run(t["code"], ROOT / f"images/runs/{t['id']}.svg", t["order"], colour, f"{t['code'].name} with example output")
        at += len(part) + 1
    animate.build_banner(doc, [p[0]["part"] for p in parts], ROOT / "images/animated/banner.svg", outlines)
    build_site(doc, parts)
    for n in range(1, len(parts) + 1):
        build_part(n, parts, files)
    write(
        ROOT / "interview-questions.md",
        "# Interview Questions\n\n[Home](README.md)\n\nTry to answer first, then open each one to check.\n\n"
        + "\n\n".join(
            f"<details>\n<summary><b>{t['order']}. {escape(t['question'], False)}</b></summary>\n\n{t['answer']}\n\n"
            f"[Read the topic →](parts/{files[int(next(i for i, p in enumerate(parts) if t in p))]}#{slug(t['title'])})\n\n</details>"
            for t in topics
        ),
    )
    readme = ROOT / "README.md"
    text = fill(readme.read_text(encoding="utf-8"), "topics", readme_topics(parts, files))
    write(readme, fill(text, "runs", readme_runs(parts, files)))
    print("built (parts, topics, code runs):", counts, "| local links checked:", check_links())


def check_links():
    """Fail if any relative link, image or #anchor in the Markdown files is broken."""
    docs = [p for p in ROOT.rglob("*.md") if not any(d.startswith(".") for d in p.relative_to(ROOT).parts[:-1])]
    anchors = {p: {slug(h) for h in re.findall(r"^#+ (.+)$", p.read_text(encoding="utf-8"), re.M)} for p in docs}
    checked = 0
    for doc in docs:
        text = re.sub(r"```.*?```", "", doc.read_text(encoding="utf-8"), flags=re.S)
        for link in re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text):
            if re.match(r"[a-z]+:", link):
                continue
            path, _, anchor = unquote(link).partition("#")
            target = (doc.parent / path).resolve() if path else doc
            assert target.exists(), f"{doc.name}: missing {link}"
            assert not anchor or anchor in anchors[target], f"{doc.name}: bad anchor {link}"
            checked += 1
    return checked


if __name__ == "__main__":
    main()
