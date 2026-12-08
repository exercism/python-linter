class _BaseCell:
    def __init__(self):
        self._dependents = []

    def _add_dependent(self, cell):
        if cell not in self._dependents:
            self._dependents.append(cell)


class InputCell(_BaseCell):
    def __init__(self, initial_value):
        super().__init__()
        self._value = initial_value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if new_value == self._value:
            return

        reachable = self._collect_reachable_compute_cells()
        previous_values = {cell: cell.value for cell in reachable}

        self._value = new_value

        ordered = self._topological_sort(reachable)
        for cell in ordered:
            cell._recompute()

        for cell in ordered:
            if cell.value != previous_values[cell]:
                for callback in list(cell._callbacks):
                    callback(cell.value)

    def _collect_reachable_compute_cells(self):
        visited = set()
        stack = list(self._dependents)
        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                stack.extend(current._dependents)
        return visited

    def _topological_sort(self, cells):
        in_degree = {cell: 0 for cell in cells}
        for cell in cells:
            for dep in cell._dependents:
                if dep in in_degree:
                    in_degree[dep] += 1

        ready = [cell for cell, deg in in_degree.items() if deg == 0]
        ordered = []
        while ready:
            current = ready.pop()
            ordered.append(current)
            for dep in current._dependents:
                if dep in in_degree:
                    in_degree[dep] -= 1
                    if in_degree[dep] == 0:
                        ready.append(dep)
        return ordered


class ComputeCell(_BaseCell):
    def __init__(self, inputs, compute_function):
        super().__init__()
        self._inputs = list(inputs)
        self._compute_function = compute_function
        self._callbacks = []
        for parent in self._inputs:
            parent._add_dependent(self)
        self._value = self._evaluate()

    def _evaluate(self):
        return self._compute_function([cell.value for cell in self._inputs])

    def _recompute(self):
        self._value = self._evaluate()

    @property
    def value(self):
        return self._value

    def add_callback(self, callback):
        if callback not in self._callbacks:
            self._callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self._callbacks:
            self._callbacks.remove(callback)
            