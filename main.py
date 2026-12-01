#!/usr/bin/env python3
"""Release Notes From Real Life.

Generates the release notes for one human life, versioned by year, from
the bundled life.json dataset. Writes two files to the output directory
(MAKEFUN_OUTPUT_DIR, default /output):

  release-notes.md   -- the full changelog, newest release first
  release-notes.html -- the same notes as a standalone styled page

No arguments, no network, no clock, no randomness. The same bytes on
every run: the dataset is fixed, the order is fixed, and nothing in the
output depends on when or where the program runs.
"""

import html
import json
import os
import sys

SECTION_ORDER = ["Added", "Changed", "Fixed", "Removed", "Deprecated", "Known issues"]


def load_data():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "life.json"), encoding="utf-8") as handle:
        return json.load(handle)


def render_markdown(data):
    lines = []
    lines.append("# Release Notes: %s" % data["product"])
    lines.append("")
    lines.append("*%s*" % data["subtitle"])
    lines.append("")
    lines.append(data["intro"])
    lines.append("")
    lines.append("**Versioning:** %s" % data["versioning"])
    lines.append("")
    lines.append("---")
    for release in reversed(data["releases"]):
        lines.append("")
        lines.append("## %s — “%s”" % (release["version"], release["codename"]))
        lines.append("")
        lines.append("*Released %s. %s*" % (release["date"], release["tagline"]))
        lines.append("")
        for section in SECTION_ORDER:
            items = release["sections"].get(section)
            if not items:
                continue
            lines.append("### %s" % section)
            lines.append("")
            for item in items:
                lines.append("- %s" % item)
            lines.append("")
    lines.append("---")
    lines.append("")
    footer = data["footer"]
    lines.append("## System requirements")
    lines.append("")
    lines.append(footer["System requirements"])
    lines.append("")
    lines.append("## Upgrade path")
    lines.append("")
    lines.append(footer["Upgrade path"])
    lines.append("")
    lines.append("## Support")
    lines.append("")
    lines.append(footer["Support"])
    lines.append("")
    lines.append("*%s*" % footer["Note"])
    lines.append("")
    return "\n".join(lines)


CSS = """body{font-family:Georgia,serif;max-width:44rem;margin:2rem auto;
padding:0 1rem;color:#1c1c1c;background:#fdfcf8;line-height:1.55}
h1{font-size:2rem;margin-bottom:.2rem}h2{border-top:2px solid #1c1c1c;
padding-top:1rem;margin-top:2rem}h3{margin-bottom:.2rem}
.subtitle{font-style:italic;color:#555}.meta{font-style:italic;color:#555}
ul{margin-top:.2rem}.note{font-style:italic;color:#555;margin-top:2rem;
border-top:1px solid #999;padding-top:1rem}
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Release Notes: {product}</title>
<style>{css}</style>
</head>
<body>
<h1>Release Notes: {product}</h1>
<p class="subtitle">{subtitle}</p>
<p>{intro}</p>
<p><strong>Versioning:</strong> {versioning}</p>
{releases}
<h2>System requirements</h2>
<p>{sysreq}</p>
<h2>Upgrade path</h2>
<p>{upgrade}</p>
<h2>Support</h2>
<p>{support}</p>
<p class="note">{note}</p>
</body>
</html>
"""


def render_html(data):
    parts = []
    for release in reversed(data["releases"]):
        parts.append("<h2>%s &mdash; &ldquo;%s&rdquo;</h2>" % (
            html.escape(release["version"]), html.escape(release["codename"])))
        parts.append('<p class="meta">Released %s. %s</p>' % (
            html.escape(release["date"]), html.escape(release["tagline"])))
        for section in SECTION_ORDER:
            items = release["sections"].get(section)
            if not items:
                continue
            parts.append("<h3>%s</h3>" % html.escape(section))
            parts.append("<ul>")
            for item in items:
                parts.append("<li>%s</li>" % html.escape(item))
            parts.append("</ul>")
    footer = data["footer"]
    return HTML_TEMPLATE.format(
        product=html.escape(data["product"]),
        css=CSS,
        subtitle=html.escape(data["subtitle"]),
        intro=html.escape(data["intro"]),
        versioning=html.escape(data["versioning"]),
        releases="\n".join(parts),
        sysreq=html.escape(footer["System requirements"]),
        upgrade=html.escape(footer["Upgrade path"]),
        support=html.escape(footer["Support"]),
        note=html.escape(footer["Note"]),
    )


def write_file(path, content):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(content)
    os.chmod(path, 0o644)


def main():
    data = load_data()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    markdown = render_markdown(data)
    page = render_html(data)
    write_file(os.path.join(output_dir, "release-notes.md"), markdown)
    write_file(os.path.join(output_dir, "release-notes.html"), page)
    print("wrote release-notes.md (%d bytes) and release-notes.html (%d bytes)"
          % (len(markdown.encode("utf-8")), len(page.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
