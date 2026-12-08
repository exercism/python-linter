import re


def parse(markdown):
    lines = markdown.split('\n')
    res = ''
    in_list = False
    in_list_append = False
    for i in lines:
        if re.match('###### (.*)', i) is not None:
            i = '<h6>' + i[7:] + '</h6>'
        elif re.match('##### (.*)', i) is not None:
            i = '<h5>' + i[6:] + '</h5>'
        elif re.match('#### (.*)', i) is not None:
            i = '<h4>' + i[5:] + '</h4>'
        elif re.match('### (.*)', i) is not None:
            i = '<h3>' + i[4:] + '</h3>'
        elif re.match('## (.*)', i) is not None:
            i = '<h2>' + i[3:] + '</h2>'
        elif re.match('# (.*)', i) is not None:
            i = '<h1>' + i[2:] + '</h1>'
        m = re.match(r'\* (.*)', i)
        if m:
            if not in_list:
                in_list = True
                is_bold = False
                is_italic = False
                curr = m.group(1)
                m1 = re.match('(.*)__(.*)__(.*)', curr)
                if m1:
                    curr = m1.group(1) + '<strong>' + \
                        m1.group(2) + '</strong>' + m1.group(3)
                    is_bold = True
                m1 = re.match('(.*)_(.*)_(.*)', curr)
                if m1:
                    curr = m1.group(1) + '<em>' + m1.group(2) + \
                        '</em>' + m1.group(3)
                    is_italic = True
                i = '<ul><li>' + curr + '</li>'
            else:
                is_bold = False
                is_italic = False
                curr = m.group(1)
                m1 = re.match('(.*)__(.*)__(.*)', curr)
                if m1:
                    is_bold = True
                m1 = re.match('(.*)_(.*)_(.*)', curr)
                if m1:
                    is_italic = True
                if is_bold:
                    curr = m1.group(1) + '<strong>' + \
                        m1.group(2) + '</strong>' + m1.group(3)
                if is_italic:
                    curr = m1.group(1) + '<em>' + m1.group(2) + \
                        '</em>' + m1.group(3)
                i = '<li>' + curr + '</li>'
        else:
            if in_list:
                in_list_append = True
                in_list = False

        m = re.match('<h|<ul|<p|<li', i)
        if not m:
            i = '<p>' + i + '</p>'
        m = re.match('(.*)__(.*)__(.*)', i)
        if m:
            i = m.group(1) + '<strong>' + m.group(2) + '</strong>' + m.group(3)
        m = re.match('(.*)_(.*)_(.*)', i)
        if m:
            i = m.group(1) + '<em>' + m.group(2) + '</em>' + m.group(3)
        if in_list_append:
            i = '</ul>' + i
            in_list_append = False
        res += i
    if in_list:
        res += '</ul>'
    return res
import re

# Refactoring notes:
# - The original repeated the same header / bold / italic logic in several
#   places, and used flags like in_list_append just to remember to emit
#   "</ul>". Each concern now has one small function.
# - Inline formatting (bold, italic) is applied once, to the text content
#   only, instead of being re-run on already generated HTML.
# - The six near-identical header branches became one regex that captures
#   the "#" run, and the heading level is the length of that run.
# - Bold and italic patterns are non-greedy, so several of them on one line
#   all get converted (the greedy original only handled the last pair).

HEADER = re.compile(r'(#{1,6}) (.*)')
LIST_ITEM = re.compile(r'\* (.*)')
BOLD = re.compile(r'__(.*?)__')
ITALIC = re.compile(r'_(.*?)_')


def wrap(tag, content):
    return f'<{tag}>{content}</{tag}>'


def format_inline(text):
    """Apply bold (__x__) first, then italic (_x_)."""
    text = BOLD.sub(r'<strong>\1</strong>', text)
    return ITALIC.sub(r'<em>\1</em>', text)


def parse_line(line):
    """Return (html, is_list_item) for a single line of markdown."""
    header = HEADER.match(line)
    if header:
        level = len(header.group(1))
        return wrap(f'h{level}', format_inline(header.group(2))), False

    item = LIST_ITEM.match(line)
    if item:
        return wrap('li', format_inline(item.group(1))), True

    return wrap('p', format_inline(line)), False


def parse(markdown):
    html = []
    in_list = False

    for line in markdown.split('\n'):
        line_html, is_list_item = parse_line(line)

        if is_list_item and not in_list:
            html.append('<ul>')
        elif in_list and not is_list_item:
            html.append('</ul>')
        in_list = is_list_item

        html.append(line_html)

    if in_list:
        html.append('</ul>')

    return ''.join(html)