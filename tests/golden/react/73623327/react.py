
class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self.dependents = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if self._value == new_value:
            return

        self._value = new_value

        affected = set()

        def collect(cell):
            for dependent in cell.dependents:
                if dependent not in affected:
                    affected.add(dependent)
                    collect(dependent)

        collect(self)

        pending = {
            cell: sum(1 for inp in cell.inputs if inp in affected)
            for cell in affected
        }

        ready = [
            cell for cell in affected
            if pending[cell] == 0
        ]

        changed = []

        while ready:
            cell = ready.pop(0)

            new_value = cell.compute_function(
                [inp.value for inp in cell.inputs]
            )

            if new_value != cell._value:
                cell._value = new_value
                changed.append(cell)

            for dependent in cell.dependents:
                if dependent in affected:
                    pending[dependent] -= 1

                    if pending[dependent] == 0:
                        ready.append(dependent)

        # Notify callbacks only after all cells are updated.
        for cell in changed:
            for callback in cell.callbacks[:]:
                callback(cell.value)

    def add_callback(self, callback):
        pass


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
