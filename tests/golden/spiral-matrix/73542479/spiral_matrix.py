def spiral_matrix(size):
    spiral_list = [[0 for i in range(size)] for j in range(size)]

    number = 1                                  # 지금 채울 숫자
    for ring in range((size + 1) // 2):         # 바깥 바퀴부터 안쪽으로 (바퀴 수 = 올림(size / 2))
        top = left = ring                       # 이 바퀴의 위쪽 행, 왼쪽 열
        bottom = right = size - 1 - ring        # 이 바퀴의 아래쪽 행, 오른쪽 열

        # 오른쪽으로: 위쪽 행을 왼쪽 열에서 오른쪽 열까지
        for col in range(left, right + 1):
            spiral_list[top][col] = number
            number += 1
        # 아래로: 오른쪽 열을 위쪽 행 다음부터 아래쪽 행까지
        for row in range(top + 1, bottom + 1):
            spiral_list[row][right] = number
            number += 1
        # 왼쪽으로: 아래쪽 행을 오른쪽 열 앞에서 왼쪽 열까지 (위쪽 행과 다른 줄일 때만)
        if bottom > top:
            for col in range(right - 1, left - 1, -1):
                spiral_list[bottom][col] = number
                number += 1
        # 위로: 왼쪽 열을 아래쪽 행 앞에서 위쪽 행 다음까지 (왼쪽 열과 다른 열일 때만)
        if right > left:
            for row in range(bottom - 1, top, -1):
                spiral_list[row][left] = number
                number += 1

    return spiral_list