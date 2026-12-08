"""parse md into html code

    Returns:
        _type_: _description_
    """
import re


def parse(markdown):
    lines = markdown.split('\n')
    res = ''
    in_list = False
    for line in lines:
        m = re.match(r'(#{1,6}) (.*)', line)
        if m is not None:
            length = len(m.group(1))
            html_line = f'<h{length}>' + m.group(2) + f'</h{length}>'
        m = re.match(r'\* (.*)', html_line)
        # Si on a une * dans le texte on vérifie si c'est en gras ou en italic
        if m:
            if not in_list:
                in_list = True
                html_line = '<ul><li>' + m.group(1) + '</li>'
            else:
                html_line = '<li>' + m.group(1) + '</li>'
        else:
            if in_list:
                res += '</ul>'
                in_list = False

        m = re.match('<h|<ul|<p|<li', html_line)
        if not m:
            html_line = '<p>' + line + '</p>'
        m = re.match('(.*)__(.*)__(.*)', html_line)
        if m:
            html_line = m.group(1) + '<strong>' + m.group(2) + '</strong>' + m.group(3)
        m = re.match('(.*)_(.*)_(.*)', html_line)
        if m:
            html_line = m.group(1) + '<em>' + m.group(2) + '</em>' + m.group(3)
        res += html_line
    if in_list:
        res += '</ul>'
    return res

