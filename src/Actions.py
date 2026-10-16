from abc import ABC, abstractmethod

class BaseActions(ABC):
    @abstractmethod
    def __init__(self, in_id, name):
        self._id = in_id
        self._name = name

    @abstractmethod
    def Use_action(self):
        pass


class Attack(abc):
    def __init__(self):
        super().__init__(in_id=1, name="attack",)

    def Use_action(self):
        pass

class Block(abc):
    def __init__(self):
        super().__init__(in_id=2, name="block",)

    def Use_action(self):
        pass

class Item(abc):
    def __init__(self):
        super().__init__(in_id=3, name="item",)

    def Use_action(self):
        pass

class Heal(abc):
    def __init__(self):
        super().__init__(in_id=4, name="heal",)

    def Use_action(self):
        pass