
class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self.dependents = set()

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if self._value == new_value:
            return

        self._value = new_value
        self._update_dependents()

    def _update_dependents(self):
        affected = set()

        def collect(cell):
            for dependent in cell.dependents:
                if dependent not in affected:
                    affected.add(dependent)
                    collect(dependent)

        collect(self)

        updated = []
        visited = set()

        def update(cell):
            if cell in visited:
                return

            visited.add(cell)

            for dependency in cell.inputs:
                if dependency in affected:
                    update(dependency)

            old_value = cell.value
            new_value = cell.compute_function(
                [dependency.value for dependency in cell.inputs]
            )

            cell._value = new_value

            if old_value != new_value:
                updated.append(cell)

        for cell in affected:
            update(cell)

        for cell in updated:
            for callback in list(cell.callbacks):
                callback(cell.value)


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self._value = compute_function(
            [cell.value for cell in inputs]
        )
        self.dependents = set()
        self.callbacks = []

        for cell in inputs:
            cell.dependents.add(self)

    @property
    def value(self):
        return self._value

    def add_callback(self, callback):
        if callback not in self.callbacks:
            self.callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)
