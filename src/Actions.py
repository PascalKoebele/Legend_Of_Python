from abc import ABC, abstractmethod

class BaseActions(ABC):
    @abstractmethod
    def __init__(self, in_id, name):
        self._id = in_id
        self._name = name

    @abstractmethod
    def Use_action(self):
        pass

    def Get_name(self):
        return self._name

class Attack(BaseActions):
    def __init__(self, damage):
        self._damage = damage
        super().__init__(in_id=1, name="attack",)

    def Use_action(self, target):
        # Apply this action's damage to its target.
        target.Take_damage(self._damage)

    def Raise_stat(self, amount):
        self._damage += amount

class Block(BaseActions):
    def __init__(self, block):
        # Blocking is toggled on or off when the action is selected.
        self._blocking = False
        self._block = block
        super().__init__(in_id=2, name="block",)

    def Use_action(self):
        self._blocking = not self._blocking

    def Raise_stat(self, amount):
        self._block += amount

    def Get_blocking(self):
        return self._blocking

    def Get_block(self):
        return self._block        

class Item(BaseActions):
    def __init__(self):
        super().__init__(in_id=3, name="item",)

    def Use_action(self, target):
        # Using the item action opens the player's inventory.
        target.Open_inventory()

class Heal(BaseActions):
    def __init__(self, amount):
        self._heal = amount
        super().__init__(in_id=4, name="heal",)

    def Use_action(self, target):
        # Apply this action's healing amount to its target.
        target.Take_heal(self._heal)