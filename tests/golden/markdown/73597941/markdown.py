
import re


def parse(markdown):
    lines = markdown.split("\n")
    html = []
    in_list = False

    for line in lines:

        # Convert headings (# to ######)
        heading = re.match(r"^(#{1,6}) (.*)$", line)

        if heading:
            if in_list:
                html.append("</ul>")
                in_list = False

            level = len(heading.group(1))
            content = heading.group(2)
            line = f"<h{level}>{content}</h{level}>"

        # Convert unordered list items
        elif re.match(r"^\* ", line):
            if not in_list:
                html.append("<ul>")
                in_list = True

            content = line[2:]
            line = f"<li>{content}</li>"

        else:
            # Close a list when the next line is not a list item
            if in_list:
                html.append("</ul>")
                in_list = False

        # Convert bold text
        line = re.sub(
            r"__(.+?)__",
            r"<strong>\1</strong>",
            line
        )

        # Convert italic text
        line = re.sub(
            r"_(.+?)_",
            r"<em>\1</em>",
            line
        )

        # Convert paragraphs
        if not line.startswith("<h") and not line.startswith("<ul>") and not line.startswith("<li>"):
            line = f"<p>{line}</p>"

        html.append(line)

    # Close an unordered list if it ends the Markdown input
    if in_list:
        html.append("</ul>")

    return "".join(html)
