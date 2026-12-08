class ConnectGame:
    def __init__(self, board):
        self.board = board

    def get_winner(self):
        modified_text_list = []
        for item in self.board.split("\n"):
            temper = []
            for c in item:
                if c == "O" or c == "." or c == "X":
                    temper.append(c)
            modified_text_list.append(temper)
        matrix_list = [[el for el in item] for item in modified_text_list]

        O_list = []
        X_list = []
        for row, item in enumerate(matrix_list):
            X_temper = []
            O_temper = []
            for index, element in enumerate(item):
                if element == "O":
                    O_temper.append(row + index)
                elif element == "X":
                    X_temper.append(row + index)
            O_list.append(O_temper)
            X_list.append(X_temper)

        start_x_list = [[index, item[0]] for index, item in enumerate(X_list) if item and item[0] == index]
        last_x_list = [[index, item[-1]] for index, item in enumerate(X_list) if item and item[-1] == index + len(matrix_list[0]) - 1]

        # 이웃 규칙: (줄 차이, 위치 값 차이)
        NEIGHBORS = [
            (-1, -1), (-1, 0),     # 윗줄: 본인보다 1 작거나 같음
            (0, -1), (0, 1),       # 같은 줄: 본인보다 1 작거나 1 큼
            (1, 0), (1, 1),        # 아랫줄: 본인과 같거나 1 큼
        ]

        def search(stones, start_cells, last_cells):
            # stones의 돌만 밟아서 start_cells 중 하나에서 last_cells 중 하나까지 가면 True
            candidate = {}                                    # 방문 기록 {줄: [위치 값]}

            def find_candidate(el, row):
                new_cells = []
                for dr, dv in NEIGHBORS:
                    neighbor_row = row + dr
                    new_el = el + dv
                    if 0 <= neighbor_row < len(stones) and new_el in stones[neighbor_row]:
                        if new_el not in candidate.get(neighbor_row, []):    # 아직 후보가 아닐 때만
                            candidate.setdefault(neighbor_row, []).append(new_el)
                            new_cells.append((new_el, neighbor_row))
                return new_cells

            current = []                                      # 이번 차례에 처리할 칸들
            for el, row in start_cells:
                candidate.setdefault(row, []).append(el)      # 시작 칸도 방문 기록에 넣음
                current.append((el, row))

            while current:                                    # 처리할 칸이 남아 있는 동안
                if any(cell in last_cells for cell in current):
                    return True                               # 도착 칸에 닿았으면 연결됨
                next_current = []                             # 다음 차례에 처리할 칸들
                for el, row in current:
                    next_current += find_candidate(el, row)
                current = next_current                        # 새로 찾은 칸만 다음 차례로
            return False

        # X: 왼쪽 → 오른쪽
        x_starts = [(item, index) for index, item in start_x_list]
        x_goals = {(item, index) for index, item in last_x_list}
        # O: 위 → 아래 (첫 줄의 O에서 출발, 마지막 줄의 O에 도착)
        o_starts = [(el, 0) for el in O_list[0]]
        o_goals = {(el, len(O_list) - 1) for el in O_list[-1]}

        if search(X_list, x_starts, x_goals):
            return "X"
        if search(O_list, o_starts, o_goals):
            return "O"
        return ""