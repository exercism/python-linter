class ObservableCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self.dependents = []

    def add_dependent(self, dependent):
        self.dependents.append(dependent)

    def update_dependents(self):
        for dependent in self.dependents:
            dependent.update()
            

class InputCell(ObservableCell):
    def __init__(self, initial_value):
        super().__init__(initial_value)
    
    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if new_value != self._value:
            recursive_dependents = self.get_recursive_dependents()

            old_values = {
                cell: cell.value
                for cell in recursive_dependents
            }

            self._value = new_value
            self.update_dependents()

            for dependent in recursive_dependents:
                if dependent.value != old_values[dependent]:
                    dependent.run_callbacks()

    def get_recursive_dependents(self):
        result = set()

        def collect_dependents(cell):
            for dependent in cell.dependents:
                if dependent not in result:
                    result.add(dependent)
                    collect_dependents(dependent)

        collect_dependents(self)
        return result

            
class ComputeCell(ObservableCell):
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self.callbacks = []
        
        super().__init__(self.compute_value(inputs))

        for cell in inputs:
            cell.add_dependent(self)

    def compute_value(self, inputs):
        return self.compute_function([cell.value for cell in inputs])

    def add_callback(self, callback):
        self.callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)

    def update(self):
        self.value = self.compute_value(self.inputs)

    def run_callbacks(self):
        for callback in self.callbacks:
            callback(self._value)

    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, new_value):
        if new_value != self._value:
            self._value = new_value
            self.update_dependents()