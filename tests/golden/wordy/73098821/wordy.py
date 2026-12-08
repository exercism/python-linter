"""文字题"""
import re

def answer(question):
    """解析并计算简单的数学应用题，并返回整数答案。"""

    all_yunsuan = "plus|minus|multiplied by|divided by"
    result_reg = re.compile(r"What is (-?\d+)\?")
    gong_shi_reg = re.compile(r"(-?\d+) (" + all_yunsuan + ") (-?\d+)")
    other_operation_reg = re.compile(r"What is (-?\d+) (?!" + all_yunsuan + ")[a-zA-Z]+\?")
    
    result_match = re.search(result_reg, question)

    if not result_match:
        gong_shi_match = re.search(gong_shi_reg, question)
        if not gong_shi_match:
            other_operation_match = re.search(other_operation_reg, question)
            if not other_operation_match:
                raise ValueError("syntax error")
            raise ValueError("unknown operation")     

        calc_result = ""
        num_one, yun_suan, num_two = gong_shi_match.groups()
        if yun_suan == "plus":
            calc_result = str(int(num_one) + int(num_two))
        if yun_suan == "minus":
            calc_result = str(int(num_one) - int(num_two))
        if yun_suan == "multiplied by":
            calc_result = str(int(num_one) * int(num_two))
        if yun_suan == "divided by":
            calc_result = str(int(int(num_one) / int(num_two)))

        new_question = re.sub(gong_shi_match.group(), calc_result, question)
        return answer(new_question)

    return int(result_match.group(1))