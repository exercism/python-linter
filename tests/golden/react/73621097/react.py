
class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self.dependents = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        self._value = new_value
        self.update_dependents()

    def update_dependents(self):
        # Find all compute cells affected by this input
        affected = set()

        def collect(cell):
            for dependent in cell.dependents:
                if dependent not in affected:
                    affected.add(dependent)
                    collect(dependent)

        collect(self)

        # Store their previous values
        old_values = {
            cell: cell.value for cell in affected
        }

        # Calculate how many affected compute inputs
        # each cell depends on
        indegree = {
            cell: sum(
                1 for input_cell in cell.inputs
                if input_cell in affected
            )
            for cell in affected
        }

        # Start with cells that have no affected
        # compute-cell dependencies
        queue = [
            cell for cell in affected
            if indegree[cell] == 0
        ]

        ordered = []

        while queue:
            cell = queue.pop(0)
            ordered.append(cell)

            # Recalculate this cell
            cell._value = cell.compute_function(
                [item.value for item in cell.inputs]
            )

            for dependent in cell.dependents:
                if dependent in indegree:
                    indegree[dependent] -= 1

                    if indegree[dependent] == 0:
                        queue.append(dependent)

        # Notify callbacks only after all values are updated
        for cell in ordered:
            if old_values[cell] != cell.value:
                for callback in cell.callbacks:
                    callback(cell.value)


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self._value = compute_function(
            [cell.value for cell in inputs]
        )
        self.callbacks = []
        self.dependents = []

        for cell in inputs:
            if self not in cell.dependents:
                cell.dependents.append(self)

    @property
    def value(self):
        return self._value

    def add_callback(self, callback):
        if callback not in self.callbacks:
            self.callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)
