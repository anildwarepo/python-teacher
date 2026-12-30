"""Build the course website from the lesson files.

    python -m pip install -r website/requirements.txt
    python website/build.py

The pages are written to _site/. Open _site/index.html to look at them.
Edit the lessons, never the pages: GitHub rebuilds the site after every push.
"""

import html
import json
import os
import re
import shutil
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
ASSETS = Path(__file__).resolve().parent / "assets"
REPO = os.environ.get("GITHUB_REPOSITORY", "")       # "owner/name" on GitHub, else empty

MODULES = [
    ("00_setup", "Setup", "Install Python and VS Code, and run your first program."),
    ("01_basics", "Basics", "Variables, text, numbers, and how Python thinks."),
    ("02_program_flow", "Program flow", "Make decisions, repeat things, and write functions."),
    ("03_collections", "Collections", "Lists, dictionaries, sets, and grids."),
    ("04_useful_functions", "Useful functions", "Sort, zip, count, and write neat one-liners."),
    ("05_object_oriented", "Objects", "Build your own types with classes."),
    ("06_files_and_json", "Files and JSON", "Save things, so your programs remember."),
    ("07_sql_databases", "SQL databases", "Store and search data like real apps do."),
    ("08_data_frames", "Data frames", "Explore real data with NumPy and pandas."),
    ("09_projects", "Projects", "Put it all together in three bigger programs."),
]


# ----- turning files into HTML -----

def render_markdown(text):
    """Return (title, body HTML) for a Markdown file."""
    title, text = text.split("\n", 1)
    text = re.sub(r"\n\*\*Next:\*\*.*\n?", "\n", text)            # the pager replaces it
    text = re.sub(r"\n---\s*$", "\n", text.rstrip())
    body = markdown.markdown(
        text,
        extensions=["fenced_code", "tables", "codehilite", "toc", "sane_lists"],
        extension_configs={"codehilite": {"guess_lang": False, "css_class": "code"}},
    )
    body = re.sub(r"<li>(\s*<p>)?\[ \] ", r'<li class="task">\1<span class="box" aria-hidden="true"></span>', body)
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    body = re.sub(r'href="(?!https?:)([^"]*)"', lambda match: f'href="{page_link(match[1])}"', body)
    return title.lstrip("# ").strip(), body


def page_link(target):
    """Turn a link to a Markdown file into a link to its web page."""
    target = target.replace("PROGRESS.md", "index.html").replace("README.md", "index.html")
    return re.sub(r"\.md\b", ".html", target)


def render_code(path):
    code = highlight(path.read_text(encoding="utf-8"), PythonLexer(), HtmlFormatter(cssclass="code"))
    return f'<figure class="file"><figcaption>{path.name}</figcaption>{code}</figure>'


def plain_text(body):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body))).strip()


# ----- collecting the pages -----

def make_page(source, url, module, kind, tabs=()):
    title, body = render_markdown(source.read_text(encoding="utf-8"))
    label, _, name = title.partition(": ")
    if not name:
        label, name = f"Module {module}", title
    return {"url": url, "module": module, "kind": kind, "label": label, "name": name,
            "body": body, "tabs": tabs, "folder": source.parent.relative_to(ROOT).as_posix()}


def lesson_tabs(folder):
    extras = [path for path in sorted(folder.glob("*.py"))
              if path.name not in ("lesson.py", "exercises.py", "check.py", "solutions.py")]
    examples = "".join(render_code(path) for path in [folder / "lesson.py", *extras])
    return [("Example code", examples, False),
            ("Exercises", render_code(folder / "exercises.py"), False),
            ("Solutions", render_code(folder / "solutions.py"), True)]


def collect_pages():
    """Return every page, in the order that a student should read them."""
    pages = []
    for number, (name, _, _) in enumerate(MODULES):
        folder = ROOT / name
        intro = folder / "README.md"
        if intro.exists():
            tabs = [("Example code", render_code(folder / "hello.py"), False)] if number == 0 else []
            pages.append(make_page(intro, f"{name}/index.html", number, "intro", tabs))
        for lesson in sorted(path for path in folder.glob("[0-9]*") if (path / "README.md").exists()):
            url = f"{lesson.relative_to(ROOT).as_posix()}/index.html"
            if (lesson / "check.py").exists():
                pages.append(make_page(lesson / "README.md", url, number, "lesson", lesson_tabs(lesson)))
            else:
                tabs = [("Starter code", render_code(lesson / "starter.py"), False),
                        ("Solution", render_code(lesson / "solution.py"), True)]
                pages.append(make_page(lesson / "README.md", url, number, "project", tabs))
        practice = folder / "practice.md"
        if practice.exists():
            answers = "".join(render_code(path) for path in sorted((folder / "practice_solutions").glob("*.py")))
            page = make_page(practice, f"{name}/practice.html", number, "practice", [("Sample answers", answers, True)])
            page["label"], page["name"] = f"Module {number}", "Practice: real-world problems"
            pages.append(page)
    return pages


# ----- the parts that every page shares -----

def sidebar(pages, current, base):
    parts = []
    for number, (_, name, _) in enumerate(MODULES):
        links = []
        for page in (page for page in pages if page["module"] == number):
            here = ' aria-current="page"' if page is current else ""
            links.append(f'<li><a href="{base}{page["url"]}" data-page="{page["url"]}"{here}>'
                         f'<span class="tick" aria-hidden="true"></span>{html.escape(page["name"])}</a></li>')
        is_open = " open" if current and current.get("module") == number else ""
        parts.append(f'<details class="m{number}"{is_open}><summary><span class="num">{number}</span>{name}</summary>'
                     f'<ul>{"".join(links)}</ul></details>')
    help_here = ' aria-current="page"' if current and current["url"] == "HELP.html" else ""
    return "".join(parts) + f'<a class="help" href="{base}HELP.html"{help_here}>Help with errors, and glossary</a>'


def layout(title, content, pages, current, base, css_class=""):
    github = f'<a class="gh" href="https://github.com/{REPO}">GitHub</a>' if REPO else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="A free Python course for complete beginners, with lessons, exercises and projects.">
<link rel="icon" href="{base}assets/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}assets/style.css">
<script>try{{const t=localStorage.getItem("py-theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body class="{css_class}" data-base="{base}" data-page="{current["url"] if current else ""}">
<a class="skip" href="#main">Skip to the lesson</a>
<header class="top">
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Lessons</button>
  <a class="brand" href="{base}index.html"><span aria-hidden="true">&gt;&gt;&gt;</span> Learn Python</a>
  <div class="search"><input type="search" id="search" placeholder="Search: zip, loops, KeyError" aria-label="Search the course" autocomplete="off">
  <div id="results" hidden></div></div>
  {github}<button class="theme" type="button" aria-label="Switch between light and dark">◐</button>
</header>
<div class="shell">
<nav id="nav" aria-label="Lessons">{sidebar(pages, current, base)}</nav>
<main id="main">{content}</main>
</div>
<script src="{base}assets/search.js" defer></script>
<script src="{base}assets/site.js" defer></script>
</body>
</html>
"""


def lesson_content(page, previous, following, base):
    number = page["module"]
    tabs = [("Read", f'<article class="prose">{page["body"]}</article>', False), *page["tabs"]]
    buttons = panels = ""
    if len(tabs) > 1:
        for i, (name, _, _) in enumerate(tabs):
            buttons += (f'<button role="tab" type="button" id="tab{i}" aria-controls="panel{i}" '
                        f'aria-selected="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}">{name}</button>')
        buttons = f'<div class="tabs" role="tablist" aria-label="Parts of this lesson">{buttons}</div>'
    for i, (name, body, secret) in enumerate(tabs):
        if secret:
            body = (f'<details class="secret"><summary>I\'ve tried it myself. Show me!</summary>{body}</details>')
        role = f' role="tabpanel" aria-labelledby="tab{i}"' if buttons else ""
        panels += f'<section class="panel" id="panel{i}"{role}>{body}</section>'
    source = (f'<a href="https://github.com/{REPO}/tree/main/{page["folder"]}">Files for this page</a>' if REPO else "")
    pager = ""
    if previous:
        pager += f'<a class="prev" href="{base}{previous["url"]}"><small>Previous</small>{html.escape(previous["name"])}</a>'
    if following:
        pager += (f'<a class="next m{following["module"]}" href="{base}{following["url"]}"><small>Next</small>'
                  f'{html.escape(following["name"])}</a>')
    return f"""<div class="m{number}">
<header class="title"><p>{html.escape(page["label"])}</p><h1>{html.escape(page["name"])}</h1></header>
{buttons}{panels}
<div class="done-row"><button class="done" type="button" aria-pressed="false">Mark as done</button>{source}</div>
<nav class="pager" aria-label="Previous and next">{pager}</nav></div>"""


def home_content(pages):
    cards = ""
    for number, (_, name, summary) in enumerate(MODULES):
        mine = [page for page in pages if page["module"] == number]
        dots = "".join(f'<a href="{page["url"]}" data-page="{page["url"]}" title="{html.escape(page["name"])}" '
                       f'aria-label="{html.escape(page["name"])}"></a>' for page in mine)
        cards += (f'<li class="card m{number}"><span class="num" aria-hidden="true">{number}</span>'
                  f'<div><h3><a href="{mine[0]["url"]}">{name}</a></h3><p>{summary}</p><div class="dots">{dots}</div></div></li>')
    if REPO:
        get_it = (f'<a class="button second" href="https://github.com/{REPO}/archive/refs/heads/main.zip">Download the files</a>')
        clone = f"<pre><code>git clone https://github.com/{REPO}.git</code></pre>"
    else:
        get_it = clone = ""
    lessons = sum(page["kind"] == "lesson" for page in pages)
    return f"""<section class="hero">
<div><h1>Learn Python by writing Python.</h1>
<p>{lessons} short lessons, from your first <code>print</code> to databases and data science. No experience needed.</p>
<p class="actions"><a class="button" id="start" href="{pages[0]["url"]}">Start with setup</a>{get_it}</p></div>
<div class="terminal" aria-hidden="true"><div class="bar"><i></i><i></i><i></i><span>check.py</span></div>
<pre><b>$ python3 check.py</b>
<span class="ok">✅ Exercise 1: average</span>
<span class="ok">✅ Exercise 2: rectangle_area</span>
<span class="no">❌ Exercise 3: welcome('Ali')</span>
   Expected: 'Welcome, Ali!'
   You got:  'Welcome Ali!'
   <em>So close. Fix it, run it again.</em>
<b>$ <span class="cursor"></span></b></pre></div>
</section>
<section class="progress"><div class="meter" role="progressbar" aria-label="Your progress" aria-valuemin="0" aria-valuemax="{len(pages)}" aria-valuenow="0"><span></span></div>
<p id="count">0 of {len(pages)} done</p></section>
<h2>The course</h2><ol class="cards">{cards}</ol>
<section class="how"><h2>How it works</h2>
<p>Read the lessons here, and write your code on your own computer. The course files include a checker
that tests your answers and gives you hints.</p>{clone}
<p>New to this? <a href="00_setup/index.html">The setup guide</a> explains every step.
Stuck on an error? <a href="HELP.html">Look it up here</a>.</p>
<p class="note">Your progress is saved in this browser only.</p></section>"""


# ----- writing the site -----

def write(url, text):
    path = SITE / url
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    shutil.rmtree(SITE, ignore_errors=True)
    shutil.copytree(ASSETS, SITE / "assets")
    pages = collect_pages()

    write("index.html", layout("Learn Python", home_content(pages), pages, None, "", "home"))
    for i, page in enumerate(pages):
        base = "../" * page["url"].count("/")
        previous = pages[i - 1] if i else None
        following = pages[i + 1] if i + 1 < len(pages) else None
        content = lesson_content(page, previous, following, base)
        write(page["url"], layout(f'{page["name"]} | Learn Python', content, pages, page, base))

    title, body = render_markdown((ROOT / "HELP.md").read_text(encoding="utf-8"))
    help_page = {"url": "HELP.html", "name": title, "module": None}
    content = f'<header class="title"><h1>{title}</h1></header><article class="prose">{body}</article>'
    write("HELP.html", layout(f"{title} | Learn Python", content, pages, help_page, ""))

    index = [{"u": page["url"], "t": page["name"], "l": page["label"], "x": plain_text(page["body"])} for page in pages]
    index.append({"u": "HELP.html", "t": title, "l": "Help", "x": plain_text(body)})
    write("assets/search.js", f"window.COURSE={json.dumps(index, ensure_ascii=False)};")

    for data in ROOT.glob("[0-9]*/*.csv"):                 # files that the pages link to
        shutil.copy(data, SITE / data.relative_to(ROOT))
    (SITE / ".nojekyll").touch()
    print(f"Built {len(pages) + 2} pages in {SITE}")


if __name__ == "__main__":
    main()
