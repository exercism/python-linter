from typing import Callable


class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self._dependents: list["ComputeCell"] = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if self._value == new_value:
            return
        self._value = new_value
        _propagate([self])


class ComputeCell:
    def __init__(self, inputs: list, compute_function: Callable):
        self._inputs = inputs
        self._compute_function = compute_function
        self._dependents: list["ComputeCell"] = []
        self._callbacks: set[Callable] = set()
        self._value = self._compute()
        for cell in self._inputs:
            cell._dependents.append(self)

    def _compute(self):
        return self._compute_function([cell.value for cell in self._inputs])

    @property
    def value(self):
        return self._value

    def add_callback(self, callback: Callable):
        self._callbacks.add(callback)

    def remove_callback(self, callback: Callable):
        self._callbacks.discard(callback)


def _collect_reachable(sources: list) -> list[ComputeCell]:
    visited: set[int] = set()
    ordered: list[ComputeCell] = []

    def dfs(cell):
        for dep in cell._dependents:
            if id(dep) not in visited:
                visited.add(id(dep))
                dfs(dep)
                ordered.append(dep)

    for src in sources:
        dfs(src)

    ordered.reverse()
    return ordered


def _propagate(sources: list):
    topo_cells = _collect_reachable(sources)
    snapshots = {id(cell): cell.value for cell in topo_cells}

    for cell in topo_cells:
        cell._value = cell._compute()

    for cell in topo_cells:
        if cell.value != snapshots[id(cell)]:
            for cb in list(cell._callbacks):
                cb(cell.value)