import math

OPS = ["plus", "minus", "dividedby", "multipliedby"]


def answer(question: str):
    try:
        if question.startswith("What is") and question.endswith("?"):
            segs = question[:-1].split(" ")[2:]
            if len(segs) == 0:
                raise ValueError("syntax error")
            updated_segs = []
            for index, seg in enumerate(segs):
                try:
                    if math.isfinite(float(seg)):
                        updated_segs.append(seg)
                except:
                    if seg == "by":
                        continue
                    elif (
                        (seg == "divided" or seg == "multiplied")
                        and index != len(segs) - 1
                        and segs[index + 1] == "by"
                    ):
                        updated_segs.append(f"{seg}by")
                    elif seg == "plus" or seg == "minus":
                        updated_segs.append(seg)
                    else:
                        raise ValueError("unknown operation")
            if math.isfinite(float(updated_segs[-1])):
                result = 0
                op = ""
                for index, text in enumerate(updated_segs):
                    print(f"index {index}")
                    if index % 2 == 0:
                        print(f"op is {op} result is {result}")
                        value = int(text)
                        if index == 0 or op == "plus":
                            result += value
                        elif op == "minus":
                            result -= value
                        elif op == "dividedby":
                            result //= value
                        else:
                            result *= value
                    else:
                        if text in OPS:
                            op = text
                        else:
                            raise ValueError("syntax error")
                return result
    except ValueError as e:
        if str(e) == "unknown operation":
            raise
        raise ValueError("syntax error")
