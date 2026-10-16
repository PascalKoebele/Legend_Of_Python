from abc import ABC, abstractmethod

class BaseItem(ABC):
    @abstractmethod
    def __init__(self, in_id, name, description, item_type):
        self._id = in_id
        self._name = name
        self._description = description
        self._item_type = item_type

    @abstractmethod
    def Get_item(self):
        pass

    @abstractmethod
    def Use_item(self):
        pass

    @abstractmethod
    def Discard_item(self):
        pass

class Potion(BaseItem):
    def __init__(self, in_id, name, description, item_type):
        super().__init__(in_id, name, description, item_type)

class Shield(BaseItem):
    def __init__(self, in_id, name, description, item_type):
        super().__init__(in_id, name, description, item_type)

class Sword(BaseItem):
    def __init__(self, in_id, name, description, item_type):
        super().__init__(in_id, name, description, item_type)