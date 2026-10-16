from abc import ABC, abstractmethod

class BaseActions(ABC):
    @abstractmethod
    def __init__(self, in_id, event_type, state, outcome, mq_details):
        self._id = in_id
        self._event_type = event_type
        self._state = state
        self._outcome = outcome
        self._mq_details = mq_details

    @abstractmethod
    def _Trigger_event(self):
        pass

    @abstractmethod
    def _Send_message(self):
        pass

class Fight(BaseActions):
    def __init__(self, in_id = 1, event_type = "fight", state = "opened", outcome = "na", mq_details = None):
        self._mob_list = tbd
        super().__init__(in_id, event_type, state, outcome, mq_details)

    def _Prepare_encounter(self):
        spawns = self._mob_list
        return spawns

    def _Send_message(self):
        spawns = self._Prepare_encounter()

class Items(BaseActions):
    def __init__(self, in_id = 1, event_type = "fight", state = "opened", outcome = "na", mq_details = None):
        self._item_list = tbd
        super().__init__(in_id, event_type, state, outcome, mq_details)

    def _Prepare_drop(self):
        spawns = self._item_list
        return spawns

    def _Send_message(self):
        spawns = self._Prepare_drop()

class Heal(BaseActions):
    def __init__(self, in_id = 1, event_type = "fight", state = "opened", outcome = "na", mq_details = None):
        super().__init__(in_id, event_type, state, outcome, mq_details)

    def _Calculate_amount(self):
        return

    def _Send_message(self):
        spawns = self._Calculate_amount()