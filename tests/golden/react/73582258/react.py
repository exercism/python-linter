
class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self._dependents = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if self._value == new_value:
            return

        self._value = new_value
        _update_dependents(self)


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self._value = compute_function(
            [cell.value for cell in inputs]
        )
        self._dependents = []
        self._callbacks = []

        for cell in inputs:
            if self not in cell._dependents:
                cell._dependents.append(self)

    @property
    def value(self):
        return self._value

    def add_callback(self, callback):
        self._callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self._callbacks:
            self._callbacks.remove(callback)


def _update_dependents(source):
    # Collect every compute cell affected by this update.
    affected = set()
    stack = list(source._dependents)

    while stack:
        cell = stack.pop()

        if cell in affected:
            continue

        affected.add(cell)
        stack.extend(cell._dependents)

    # Count dependencies between affected compute cells.
    indegree = {
        cell: sum(
            1 for dependency in cell.inputs
            if dependency in affected
        )
        for cell in affected
    }

    # Start with cells whose affected inputs are already updated.
    queue = [
        cell for cell in affected
        if indegree[cell] == 0
    ]

    changed_cells = []

    # Recompute in topological order.
    while queue:
        cell = queue.pop(0)

        old_value = cell._value
        new_value = cell.compute_function(
            [dependency.value for dependency in cell.inputs]
        )

        cell._value = new_value

        if old_value != new_value:
            changed_cells.append(cell)

        for dependent in cell._dependents:
            if dependent in indegree:
                indegree[dependent] -= 1

                if indegree[dependent] == 0:
                    queue.append(dependent)

    # Notify callbacks only after all values have stabilized.
    for cell in changed_cells:
        for callback in cell._callbacks[:]:
            callback(cell.value)
            
