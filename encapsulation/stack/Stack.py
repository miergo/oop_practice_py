class Stack:
    """Stack class implements a last in first out LIFO algorithm."""

    def __init__(self, starting_stack_as_list=None):
        if starting_stack_as_list is None:
            self.data_list = []
        else:
            self.data_list = starting_stack_as_list[:]

    def push(self, item):
        """Add an item to the top of the stack."""
        self.data_list.append(item)

    def pop(self):
        """Remove and return the item on the top of the stack."""
        if len(self.data_list) == 0:
            raise IndexError
        element = self.data_list.pop()
        return element

    def peek(self):
        # Retrieve the top item, without removing it
        item = self.data_list[-1]
        return item

    def get_size(self):
        n_elements = len(self.data_list)
        return n_elements

    def show(self):
        # Show the stack in a vertical orientation
        print("Stack is: ")
        for value in reversed(self.data_list):
            print("  ", value)
