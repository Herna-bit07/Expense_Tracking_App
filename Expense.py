class Expense(object):
    
    def __init__(self, name, category, cost):
        self.name = name
        self.category = category
        self.cost = cost

    def __repr__(self):
        return f"[ Expense: {self.name}, {self.category}, ${self.cost:.2f} ]"