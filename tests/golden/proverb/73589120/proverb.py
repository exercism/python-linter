def proverb(*input_list,qualifier = None):

    if not input_list: return []
    if len(input_list) == 1:
        if qualifier: return [f"And all for the want of a {qualifier} {input_list[0]}."]
        else: return [f"And all for the want of a {input_list[0]}."]

    lines = [f"For want of a {item1} the {item2} was lost." for item1, item2 in zip(input_list, input_list[1:])]
    first_item = f"{qualifier} {input_list[0]}" if qualifier else input_list[0]
    return lines + [f"And all for the want of a {first_item}."]