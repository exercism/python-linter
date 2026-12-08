class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self._dependents = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if new_value == self._value:
            return
        self._value = new_value
        _propagate_from(self)


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self._inputs = list(inputs)
        self._compute_function = compute_function
        self._dependents = []
        self._callbacks = set()

        for cell in self._inputs:
            cell._dependents.append(self)

        self._value = self._evaluate()

    @property
    def value(self):
        return self._value

    def _evaluate(self):
        return self._compute_function([cell.value for cell in self._inputs])

    def add_callback(self, callback):
        self._callbacks.add(callback)

    def remove_callback(self, callback):
        self._callbacks.discard(callback)


def _collect_reachable_compute_cells(source_cell):
    visited = set()
    stack = list(source_cell._dependents)

    while stack:
        cell = stack.pop()
        if cell not in visited:
            visited.add(cell)
            stack.extend(cell._dependents)

    return visited


def _topological_sort(affected_cells):
    in_degree = {cell: 0 for cell in affected_cells}
    for cell in affected_cells:
        for dep in cell._dependents:
            if dep in in_degree:
                in_degree[dep] += 1

    queue = [cell for cell, deg in in_degree.items() if deg == 0]
    ordered = []

    while queue:
        current = queue.pop(0)
        ordered.append(current)
        for dep in current._dependents:
            if dep in in_degree:
                in_degree[dep] -= 1
                if in_degree[dep] == 0:
                    queue.append(dep)

    return ordered


def _propagate_from(input_cell):
    affected = _collect_reachable_compute_cells(input_cell)
    if not affected:
        return

    ordered_cells = _topological_sort(affected)
    changed_cells = []

    for cell in ordered_cells:
        new_val = cell._evaluate()
        if new_val != cell._value:
            cell._value = new_val
            changed_cells.append(cell)

    for cell in changed_cells:
        for callback in list(cell._callbacks):
            callback(cell._value)