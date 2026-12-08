
class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self.compute_cells = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if self._value != new_value:
            self._value = new_value

            cells = []
            self.collect_cells(cells)

            pending = list(cells)
            ordered = []

            while pending:
                for cell in pending:
                    ready = True

                    for dependency in cell.inputs:
                        if dependency in pending:
                            ready = False
                            break

                    if ready:
                        ordered.append(cell)
                        pending.remove(cell)
                        break

            changed = []

            for cell in ordered:
                old_value = cell.value
                cell.value = cell.calculate()

                if old_value != cell.value:
                    changed.append(cell)

            for cell in changed:
                for callback in cell.callbacks:
                    callback(cell.value)

    def collect_cells(self, cells):
        for cell in self.compute_cells:
            if cell not in cells:
                cells.append(cell)
                cell.collect_cells(cells)


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self.callbacks = []
        self.compute_cells = []

        self.value = self.calculate()

        for cell in inputs:
            cell.compute_cells.append(self)

    def calculate(self):
        values = [cell.value for cell in self.inputs]
        return self.compute_function(values)

    def collect_cells(self, cells):
        for cell in self.compute_cells:
            if cell not in cells:
                cells.append(cell)
                cell.collect_cells(cells)

    def add_callback(self, callback):
        if callback not in self.callbacks:
            self.callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)
