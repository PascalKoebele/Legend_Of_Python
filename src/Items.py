from abc import ABC, abstractmethod

class BaseItem(ABC):
    @abstractmethod
    def __init__(self, name, description):
        # Shared display data used by the item.
        self._name = name
        self._description = description

    @abstractmethod
    def Use_item(self):
        pass
    
    def Get_name(self):
        return self._name
    
class Potion(BaseItem):
    def __init__(self, size):
        self._size = size
        super().__init__(f"Potion({size})", "Potion that restores Health")

    def Use_item(self, target):
        # Potion size determines the amount of health restored.
        target.Take_heal(self._size * (10))

class Shield(BaseItem):
    def __init__(self, blocking):
        self._blocking = blocking
        super().__init__(f"Shield({blocking})", "Blocks a certain amount of Damage")

    def Use_item(self, target):
        # Increase the target's block strength for future incoming attacks.
        target.Raise_block(self._blocking)

class Sword(BaseItem):
    def __init__(self, sharpness):
        self._sharpness = sharpness
        super().__init__(f"Sword({sharpness})", "Boosts Players attack")
    def Use_item(self, target):
            # Increase the target's attack damage.
            target.Raise_damage(self._sharpness)

class Empty(BaseItem):
    # Represents an unused inventory slot.
    def __init__(self):
        super().__init__("", "")

    def Use_item(self):
        pass