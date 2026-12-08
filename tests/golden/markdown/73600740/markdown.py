
import re


def convert_format(text):
    """Convert bold and italic Markdown formatting into HTML."""
    text = re.sub(r"__(.+?)__", r"<strong>\1</strong>", text)
    text = re.sub(r"_(.+?)_", r"<em>\1</em>", text)
    return text


def parse(markdown):
    lines = markdown.split("\n")
    result = []
    in_list = False

    for line in lines:
        # Convert headings.
        heading = re.match(r"^(#{1,6}) (.*)$", line)

        if heading:
            level = len(heading.group(1))
            content = convert_format(heading.group(2))
            line = f"<h{level}>{content}</h{level}>"

        # Convert unordered list items.
        elif line.startswith("* "):
            content = convert_format(line[2:])

            if not in_list:
                result.append("<ul>")
                in_list = True

            result.append(f"<li>{content}</li>")
            continue

        else:
            # Close the list when the next non-list line appears.
            if in_list:
                result.append("</ul>")
                in_list = False

            # Convert ordinary paragraphs.
            if not line.startswith(("<h", "<p", "<ul", "<li")):
                line = f"<p>{line}</p>"

            line = convert_format(line)

        result.append(line)

    # Close a list if the Markdown ends with list items.
    if in_list:
        result.append("</ul>")

    return "".join(result)

import re


def convert_format(text):
    """Convert bold and italic Markdown formatting into HTML."""
    text = re.sub(r"__(.+?)__", r"<strong>\1</strong>", text)
    text = re.sub(r"_(.+?)_", r"<em>\1</em>", text)
    return text


def parse(markdown):
    lines = markdown.split("\n")
    result = []
    in_list = False

    for line in lines:
        # Convert headings.
        heading = re.match(r"^(#{1,6}) (.*)$", line)

        if heading:
            level = len(heading.group(1))
            content = convert_format(heading.group(2))
            line = f"<h{level}>{content}</h{level}>"

        # Convert unordered list items.
        elif line.startswith("* "):
            content = convert_format(line[2:])

            if not in_list:
                result.append("<ul>")
                in_list = True

            result.append(f"<li>{content}</li>")
            continue

        else:
            # Close the list when the next non-list line appears.
            if in_list:
                result.append("</ul>")
                in_list = False

            # Convert ordinary paragraphs.
            if not line.startswith(("<h", "<p", "<ul", "<li")):
                line = f"<p>{line}</p>"

            line = convert_format(line)

        result.append(line)

    # Close a list if the Markdown ends with list items.
    if in_list:
        result.append("</ul>")

    return "".join(result)
