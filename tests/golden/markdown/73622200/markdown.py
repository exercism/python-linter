
import re


def parse_inline(text):
    """Convert bold and italic Markdown into HTML."""
    text = re.sub(r'__(.*?)__', r'<strong>\1</strong>', text)
    text = re.sub(r'_(.*?)_', r'<em>\1</em>', text)
    return text


def parse_heading(line):
    """Convert Markdown headings into HTML."""
    match = re.match(r'^(#{1,6}) (.*)$', line)

    if match:
        level = len(match.group(1))
        content = match.group(2)
        return f'<h{level}>{content}</h{level}>'

    return None


def parse(markdown):
    lines = markdown.split('\n')
    result = []
    in_list = False

    for line in lines:

        # Check for headings
        heading = parse_heading(line)

        if heading is not None:
            line = heading

        # Check for unordered list items
        list_match = re.match(r'^\* (.*)$', line)

        if list_match:
            content = parse_inline(list_match.group(1))

            if not in_list:
                result.append('<ul>')
                in_list = True

            result.append(f'<li>{content}</li>')
            continue

        # Close list when the next non-list line appears
        if in_list:
            result.append('</ul>')
            in_list = False

        # Avoid wrapping existing HTML elements in paragraphs
        if not re.match(r'^<(h[1-6]|ul|p|li)', line):
            line = f'<p>{line}</p>'

        # Convert bold and italic formatting
        line = parse_inline(line)

        result.append(line)

    # Close list if it continues until the end
    if in_list:
        result.append('</ul>')

    return ''.join(result)

