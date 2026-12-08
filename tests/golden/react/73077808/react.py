"""Module contains a basic reactive system."""


class InputCell:
    """Class InputCell is a cell with a settable value."""
    def __init__(self, initial_value):
        """Initiate the InputCell."""
        self.dependant_nodes = set()
        self.value = initial_value

    def __setattr__(self, name, value):
        """Set attributes. Fire a update chain and callback chain if the value is changed."""
        super(InputCell, self).__setattr__(name, value)
        if name == "value":
            for cell in self.dependant_nodes:
                cell.update()
            for cell in self.dependant_nodes:
                cell.fire_callback()


class ComputeCell:
    """ComputeCell has a value calculated from the value of other cells."""
    def __init__(self, inputs, compute_function):
        """Initiate the ComputeCell."""
        self.function = compute_function
        self.inputs = inputs

        self.dependant_nodes = set()
        self.callbacks = set()
        
        self.value = self.compute_value()
        self.last_callback_value = self.value

        for cell in self.inputs:
            cell.dependant_nodes.add(self)
        

    def update(self):
        """Update the value of the cell and update all dependant cells."""
        self.value = self.compute_value()

        if self.value != self.last_callback_value:
            for node in self.dependant_nodes:
                node.update()

        
    def fire_callback(self):
        """Do callback and propagate the callback chain."""
        if self.value != self.last_callback_value:
            self.last_callback_value = self.value
            for callback in self.callbacks:
                callback(self.value)
            for cell in self.dependant_nodes:
                cell.fire_callback()

    def compute_value(self):
        """Compute the value of the cell."""
        return self.function([input.value for input in self.inputs])
    
    def add_callback(self, callback):
        """Add a new callback."""
        self.callbacks.add(callback)

    def remove_callback(self, callback):
        """Remove a callback."""
        self.callbacks.discard(callback)