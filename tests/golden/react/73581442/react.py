from collections import deque


class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self._dependents = set()

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if new_value == self._value:
            return
        self._value = new_value
        self._propagate()

    def _propagate(self):
        # 1. Collect all compute cells reachable from this input cell
        reachable = set()
        stack = list(self._dependents)
        while stack:
            cell = stack.pop()
            if cell not in reachable:
                reachable.add(cell)
                stack.extend(cell._dependents)

        # 2. Compute in-degrees within the reachable subgraph
        in_degree = {cell: 0 for cell in reachable}
        for cell in reachable:
            for dep in cell._dependents:
                in_degree[dep] += 1

        # 3. Recompute cells in topological order (Kahn's algorithm)
        queue = deque(cell for cell, deg in in_degree.items() if deg == 0)
        changed = []

        while queue:
            cell = queue.popleft()
            old_value = cell._value
            cell._recompute()
            if cell._value != old_value:
                changed.append(cell)

            for dep in cell._dependents:
                in_degree[dep] -= 1
                if in_degree[dep] == 0:
                    queue.append(dep)

        # 4. Fire callbacks only after the entire graph reaches a stable state
        for cell in changed:
            cell._fire_callbacks()


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self._inputs = list(inputs)
        self._compute_function = compute_function
        self._dependents = set()
        self._callbacks = set()

        for cell in self._inputs:
            cell._dependents.add(self)

        self._value = None
        self._recompute()

    @property
    def value(self):
        return self._value

    def _recompute(self):
        self._value = self._compute_function([cell.value for cell in self._inputs])

    def add_callback(self, callback):
        self._callbacks.add(callback)

    def remove_callback(self, callback):
        self._callbacks.discard(callback)

    def _fire_callbacks(self):
        for callback in list(self._callbacks):
            callback(self._value)
