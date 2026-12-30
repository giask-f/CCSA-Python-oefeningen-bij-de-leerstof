class StackList:

    class Knoop:
        def __init__(self, data=None, volgende=None):
            self.data = data
            self.volgende = volgende


    def __init__(self):
        self.t = None

    def is_empty(self):
        return self.t == None

    def push(self, data):
        hulp = StackList.Knoop(data, self.t)
        self.t = hulp

    def peek(self):
        if self.is_empty():
            raise ValueError("Peek op lege stapel")
        return self.t.data

    def pop(self):
        if self.is_empty():
            raise ValueError("Pop op lege stapel")
        x = self.peekt.data
        self.t = self.t.volgende
        return x
        



    