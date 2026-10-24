from abc import ABC, abstractmethod
from pubsub import pub
import Actions

class BaseActors(ABC):
    @abstractmethod
    def __init__(self, name, health, action_list):
        self._name = name
        self._max_health = health
        self._current_health = health
        self._action_list = action_list

    def Is_boss(self):
        return False
    
    def Take_damage(self, damage):
        self._current_health -= damage

    def Get_health(self):
        return self._current_health

    def Get_name(self):
        return self._name
    
    def Get_action_list(self):
        return self._action_list

class Goblin(BaseActors):
    def __init__(self, name="Goblin", health=10, damage=10):
        super().__init__(name, health, action_list = [Actions.Attack(damage)])

class Mage(BaseActors):
    def __init__(self, name="Mage", health=20, damage=15, heal =6):
        super().__init__(name, health, action_list= [Actions.Attack(damage), Actions.Heal(heal)])

    def Take_heal(self, amount):
        if self._current_health < self._max_health:
            self._current_health += amount

class Knight(BaseActors):
    def __init__(self, name="Knight", health=40, damage=15, block = 3):
        super().__init__(name, health, action_list= [Actions.Attack(damage), Actions.Block(block)])

    def Take_damage(self, damage):
        self._current_health -= damage - self._action_list[1].Get_block() if self._action_list[1].Get_blocking else damage


class Player(BaseActors):
    def __init__(self, name="Player"):
        self._Topic_subscribe()
        super().__init__(name, health=200, action_list = [Actions.Attack(damage=5), Actions.Block(block = 2), Actions.Item()])

    def _Topic_subscribe(self):
            pub.subscribe(self._Use_item, "Player_use_item")
            pub.subscribe(self.Send_player, "Player_call")
            pub.subscribe(self.Action_update, "Player_action_update")
            pub.subscribe(self.Take_heal, "Player_heal")
        

    def Take_damage(self, damage):
        self._current_health -= damage - self._action_list[1].Get_block() if self._action_list[1].Get_blocking else damage
    
    def _Use_item(self, item):
        item.Use_item(self)

    def Open_inventory(self):
        pub.sendMessage("Inventory_call", prev = "player")

    def Take_heal(self, amount):
        if self._current_health < self._max_health:
            self._current_health += amount
            pub.sendMessage("Rescource_update", health = self._current_health)

    def Raise_block(self, amount):
        self._action_list[1].Raise_stat(amount)

    def Raise_damage(self, amount):
        self._action_list[0].Raise_stat(amount)

    def Send_player(self):
        pub.sendMessage("Player_send", player= self)
       
    def Action_update(self):
         pub.sendMessage("Fight_update", action_list = self._action_list)

#Bosses
#Stronger Versions of Base Enemies
class Orc(Goblin):
    def __init__(self):
        super().__init__(name="Orc", health=100, damage=20)

    def Is_boss(self):
        return True
        
class Sorcerer(Mage):
    def __init__(self):
        super().__init__(name="Sorcerer", health=200, damage=30)

    def Is_boss(self):
        return True
    
class Paladin(Knight):
    def __init__(self):
        super().__init__(name="Paladin", health=400, damage=30)

    def Is_boss(self):
        return True
