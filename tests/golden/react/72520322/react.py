from collections import deque
Q = deque()

class Observable:
    def __init__(self):
        self.callbacks = set()
        
    def notify(self, newValue):
        for callback in Q:
            callback(None)

        for callback in self.callbacks:
            callback(newValue)
            
    def register(self, callback):
        Q.append(callback)

    def add_callback(self, callback):
        self.callbacks.add(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)

class Cell(Observable):
    def __init__(self, initial_value):
        super().__init__()
        
        self._value = initial_value
        
    @property
    def value(self):
        return self._value
        
    @value.setter
    def value(self, newValue):
        if self.value != newValue:
            self._value = newValue
            self.notify(newValue)

class InputCell(Cell):
    def __init__(self, initial_value):
        super().__init__(initial_value)
        
class ComputeCell(Cell):
    def __init__(self, inputs, compute_function):
        super().__init__(None)
        
        self.inputs = inputs
        self.compute_function = compute_function
        
        self.value = self.compute()

        self.register(self.update)

    def update(self, oldValue):
        self.value = self.compute()

    def compute(self):
        input_values = [input.value for input in self.inputs]
        return self.compute_function(input_values)



    
        
    
    