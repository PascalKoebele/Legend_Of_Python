from abc import ABC, abstractmethod
from pubsub import pub
import random as ran
import Items
import Actors

class BaseEvents(ABC):
    @abstractmethod
    def __init__(self, event_type):
        self._event_type = event_type
        pub.subscribe(self._Trigger_event, "Events")

    @abstractmethod
    def _Trigger_event(self, event):
        pass

class Manager():
    def __init__(self):
        self._find = Find()
        self._fight = Fight()
        self._heal = Heal()
        self._start = Start()
        self._boss = Boss()


class Fight(BaseEvents):
    def __init__(self, mob_list= [Actors.Goblin(), Actors.Mage(), Actors.Knight()], name="fight"):
        self._mob_list = mob_list
        self._player = None
        self._Topic_subscribe()
        super().__init__(name)
        
    def _Topic_subscribe(self):
        pub.subscribe(self._Add_player, "Player_send")

    def _Add_player(self, player):
        self._player = player

    def _Prepare_encounter(self):
        spawns = ran.choice(self._mob_list)
        return [spawns]

    def _Trigger_event(self, event):
        if event.lower() == self._event_type.lower():
            spawns = self._Prepare_encounter()
            pub.sendMessage("Player_call")
            spawns.append(self._player)
            pub.sendMessage("Fight_Setup", actors = spawns)
            self._mob_list[self._mob_list.index(spawns[0])] = type(spawns[0])()

class Boss(Fight):
    def __init__(self):
        super().__init__([Actors.Orc(), Actors.Sorcerer(), Actors.Paladin()],"boss")

class Find(BaseEvents):
    def __init__(self):
        self._item_list = []
        MAX_ITEM_LEVEL = 3
        for i in range(1, MAX_ITEM_LEVEL + 1):
            self._item_list.append(Items.Potion(i))
            self._item_list.append(Items.Shield(i))
            self._item_list.append(Items.Sword(i))
        pub.subscribe(self._Item_setup, "Events_Item_setup")
        super().__init__("find")

    def _Item_setup(self):
        for i in range(0,9):
            pub.sendMessage("Inventory_update", item = Items.Empty(), change= "add")

    def _Prepare_drop(self):
        spawn = ran.choice(self._item_list)
        return spawn

    def _Trigger_event(self, event):
        if event.lower() == self._event_type.lower():
            spawn = self._Prepare_drop()
            pub.sendMessage("Inventory_update", item = spawn, change = "add")
            pub.sendMessage("Map_call")

class Heal(BaseEvents):
    def __init__(self):
        super().__init__("heal")

    def _Calculate_amount(self):
        amount = ran.randint(10,30)
        return amount

    def _Trigger_event(self, event):
        if event.lower() == self._event_type.lower():
            heal = self._Calculate_amount()
            pub.sendMessage("Player_heal", amount = heal)
            pub.sendMessage("Map_call")

class Start(BaseEvents):
    def __init__(self):
        super().__init__("start")

    def _Trigger_event(self, event):
        if event.lower() == self._event_type.lower():
            pub.sendMessage("Map_call")