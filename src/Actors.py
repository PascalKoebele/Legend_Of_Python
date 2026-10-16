from abc import ABC, abstractmethod
from Messager import Subscriber

class BaseActors(ABC):
    @abstractmethod
    def __init__(self, in_id, name, health, damage):
        self._id = in_id
        self._name = name
        self._max_health = health
        self._current_health = health
        self._damage = damage
    
    def Take_damage(self, damage):
        self._current_health -= damage

class Goblin(BaseActors):
    '''
    Weakest Enemy. Inherits all moves from BaseActors.
    '''
    def __init__(self, in_id=1, name="Goblin", health=10, damage=10):
        super().__init__(in_id, name, health, damage)

class Mage(BaseActors):
    '''
    Enemy that can heal itself. Adds a healing Move to the Base Moveset.
    '''
    def __init__(self, in_id=2, name="Mage", health=20, damage=15):
        super().__init__(in_id, name, health, damage)
    


class Knight(BaseActors):
    '''
    Enemy that blocks Attacks. Adds a blocking Move to the Base Moveset. Overwrites the Base Attack and Take_damage to facilitate the block.
    '''
    def __init__(self, in_id=3, name="Knight", health=40, damage=15):
        self._blocking = False
        super().__init__(in_id, name, health, damage)

class Player(BaseActors):
    '''
    Player Actor. Adds a healing Move to the Base Moveset.
    '''
    def __init__(self, name="Player"):
        self._current_node = None
        self._inventory = list(None)
        self._mq_details = None
        super().__init__(name, health=100, damage=5, mana=40)


#Bosses
#Stronger Versions of Base Enemies
class Orc(Goblin):
    def __init__(self):
        super().__init__(in_id=5, name="Orc", health=100, damage=20)
        
class Sorcerer(Mage):
    def __init__(self):
        super().__init__(in_id=6, name="Sorcerer", health=200, damage=30)

class Paladin(Knight):
    def __init__(self):
        super().__init__(in_id=7, name="Paladin", health=400, damage=30)

