class Fight():
    def __init__(self,in_id,actors,rounds,outcome,mq_details):
        self._in_id = in_id
        self._actors = actors
        self._round = rounds
        self._outcome = outcome
        self._mq_details = mq_details

    def _Combat_loop(self):
        pass

    def _Next_round(self):
        pass

    def _Draw_action(self):
        pass

class Round():
    def __init__(self, number, player_action, enemy_action, outcome):
        self._number = number
        self._player_action = player_action
        self._enemy_action =  enemy_action
        self._outcome = outcome
    def _Promp_player_action(self):
        pass
    def _Calc_enemy_action(self):
        pass