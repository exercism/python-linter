"""
React System
"""

from collections import deque
queue = deque()

class Observable:
    """
    """
    def __init__(self):
        self.callbacks = set()
        
    def notify(self, new_value):
        for callback in queue:
            callback()

        for callback in self.callbacks:
            callback(new_value)        

    def add_callback(self, callback):
        self.callbacks.add(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)

class Cell(Observable):
    """
    """
    def __init__(self, initial_value):
        super().__init__()
        
        self._value = initial_value
        
    @property
    def value(self):
        return self._value
        
    @value.setter
    def value(self, new_value):
        if self.value != new_value:
            self._value = new_value
            self.notify(new_value)

class InputCell(Cell):
    """
    """
    def __init__(self, initial_value):
        super().__init__(initial_value)
        
class ComputeCell(Cell):
    """
    """
    def __init__(self, inputs, compute_function):
        super().__init__(None)
        
        self.inputs = inputs
        self.compute_function = compute_function
        
        self.value = self.compute()

        queue.append(self.update)

    def update(self):
        self.value = self.compute()

    def compute(self):
        input_values = [input.value for input in self.inputs]
        return self.compute_function(input_values)



    
        
    
    