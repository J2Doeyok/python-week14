class CustomList:
    def __init__(self, value=[]):
       
        self.value = list(value)

    def __repr__(self):
        # To show the inside list when printing the object
        return f'{self.value}'

    def append(self, item):
        self.value += [item]

    def insert(self, index, item):
        if index < 0:
            index = 0
        if index > len(self.value):
            index = len(self.value)
        self.value[:] = self.value[:index] + [item] + self.value[index:]

    def pop(self, index=-1):
        if not self.value:
            raise IndexError("pop from empty list")
        if index < 0:
            index += len(self.value)
        if index < 0 or index >= len(self.value):
            raise IndexError("pop index out of range")
        item = self.value[index]
        self.value[:] = self.value[:index] + self.value[index+1:]
        return item

    def remove(self, item):
        i = 0
        while i < len(self.value):
            if self.value[i] == item:
                self.value[:] = self.value[:i] + self.value[i+1:]
                return
            i += 1
        raise ValueError(f"{item} not in list")
