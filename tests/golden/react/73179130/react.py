class InputCell:
    def __init__(self, initial_value):
        self.value = None


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.value = None

    def add_callback(self, callback):
        pass

    def remove_callback(self, callback):
        pass

from itertools import count

_order = count()


class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self._dependents = []
        self._id = next(_order)

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        self._value = new_value
        self._propagate()

    def _propagate(self):
        # Collect every compute cell that depends on this cell, directly or not
        affected = {}
        stack = list(self._dependents)
        while stack:
            cell = stack.pop()
            if cell._id not in affected:
                affected[cell._id] = cell
                stack.extend(cell._dependents)

        # Cells are created after the cells they depend on, so creation order
        # is a valid evaluation order. Each cell is recomputed exactly once.
        changed = []
        for cell_id in sorted(affected):
            cell = affected[cell_id]
            if cell._recompute():
                changed.append(cell)

        # Callbacks run once the whole system has reached its new stable state
        for cell in changed:
            cell._fire_callbacks()


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self._inputs = list(inputs)
        self._compute_function = compute_function
        self._dependents = []
        self._callbacks = []
        self._id = next(_order)
        for cell in self._inputs:
            cell._dependents.append(self)
        self._value = self._compute()

    def _compute(self):
        return self._compute_function([cell.value for cell in self._inputs])

    def _recompute(self):
        """Recompute the value; return True if it differs from before."""
        new_value = self._compute()
        changed = new_value != self._value
        self._value = new_value
        return changed

    def _fire_callbacks(self):
        for callback in list(self._callbacks):
            callback(self._value)

    @property
    def value(self):
        return self._value

    def add_callback(self, callback):
        self._callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self._callbacks:
            self._callbacks.remove(callback)