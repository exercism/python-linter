def best_hands(hands):
    #1. 같은 문양이면서 숫자순서대로
    #2. 4개같은숫자
    #3. 3개 2개 같은 숫자
    #4. 같은문양 5개
    #5. 숫자순서대로
    #6. 같은숫자3개
    #7. 2페어
    #8. 1페어
    #9. 높은숫자
    """
    스트레이트인지 
    같은 문양인지 
    J 11
    Q 12
    K 13
    A  1 
    """
    shape_dict ={
        "J" : '11',
        "Q" : '12',
        "K" : '13',
        "A" : '1'
    }

    cards = [item.split(" ") for item in hands]
    shape_list = [[i[-1] for i in item  ] for item in cards]
    number_list = [[i[:-1] for i in item] for item in cards]
    
    #문자를 숫자로 변환 코드
    for item in number_list:
        for index, c in enumerate(item):
            if c in shape_dict:
                item[index] = shape_dict[c]
    #숫자 순서 정렬
    sorted_number_list = [sorted([int(c) for c in item]) for item in number_list]
    
    #스트레이트인지 체크하는 함수 
    check_straight = []
    for item in sorted_number_list:
        if item[0] == 1 and item[-1] == 13:
            item = sorted([14 if n == 1 else n for n in item])        # A(1)만 14로
        check_straight.append(item)                            
    is_straight = [all(num[i] + 1 == num[i + 1] for i in range(4)) for num in check_straight]

    #모양이 같은지
    is_same_shape = [len(set(item)) == 1 for item in shape_list]

    #같은 숫자 몇개인지 세는 코드
    count_list = []
    for item in number_list:
        temper = []
        for num in item:
            temper.append(item.count(num))
        count_list.append(temper)
        
    four_kind = [max(counts) == 4 for counts in count_list]
    full_house = [3 in counts and 2 in counts for counts in count_list]
    three_of_kind = [3 in counts and 2 not in counts for counts in count_list]
    two_pair = [counts.count(2) == 4 for counts in count_list]
    one_pair = [counts.count(2) == 2 for counts in count_list]
    #9. 높은숫자
    high_cards = [sorted(14 if n == 1 else n for n in item) for item in sorted_number_list]
    tiebreak = []
    for item in sorted_number_list:
        nums = [14 if n == 1 else n for n in item]                        # A는 14
        ordered = sorted(nums, key=lambda n: (nums.count(n), n), reverse=True)
        if ordered == [14, 5, 4, 3, 2]:                                   # A 2 3 4 5는 5가 가장 높은 스트레이트
            ordered = [5, 4, 3, 2, 1]
        tiebreak.append(ordered)

        #1. 족보를 높은 순서대로 나열 (각 조건은 손패마다 True/False 리스트)
    rank_list = [
        [a and b for a, b in zip(is_straight, is_same_shape)],   # 1. 스트레이트 플러시
        four_kind,                                               # 2. 포카드
        full_house,                                              # 3. 풀하우스
        is_same_shape,                                           # 4. 플러시
        is_straight,                                             # 5. 스트레이트
        three_of_kind,                                           # 6. 트리플
        two_pair,                                                # 7. 투페어
        one_pair,                                                # 8. 원페어
    ]

    # 가장 높은 족보부터, 그 족보를 가진 손패가 하나라도 있으면 거기서 멈춤
    pool = list(range(len(hands)))                  # 처음엔 모든 손패
    for condition in rank_list:
        found = [i for i in range(len(hands)) if condition[i]]
        if found:
            pool = found
            break

    #9. 같은 족보끼리(또는 하이카드끼리) 높은 숫자로 비교
    candidates = pool
    for i in range(5):
        best = max(tiebreak[index][i] for index in candidates)
        candidates = [index for index in candidates if tiebreak[index][i] == best]
        if len(candidates) == 1:
            break

    

    return [hands[i] for i in candidates]
            
    