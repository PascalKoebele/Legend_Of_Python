from pubsub import pub
import random as ran

class Fight():
    def __init__(self):
        self._actors = None
        self._round = 0
        self._outcome = None
        self._player_action = None
        self._player_index = None
        self._Topic_subscribe()

    def _Topic_subscribe(self):
        pub.subscribe(self._Setup_fight, "Fight_Setup")
        pub.subscribe(self.Recieve_player_action, "Fight_player_action")
        

    def _Setup_fight(self, actors):
        self._actors = actors
        player = [player for player in self._actors if "Player" == player.Get_name()]
        self._player_index = self._actors.index(player[0])
        pub.sendMessage("Fight_call", enemy = actors[0].Get_name())

    def _Combat_loop(self):
        enemy_actions = self._Next_round()
        self._Round_outcome()
        self._Draw_action(enemy_actions)
        if self._Check_health() == -1:
            pub.sendMessage("Fight_outcome", win = False, boss=self._actors[0].Is_boss())
        elif self._Check_health() == 1:
            pub.sendMessage("Fight_outcome", win = True, boss=self._actors[0].Is_boss())

    def _Next_round(self):
        x = Round(self._round,self._actors,self._player_index, self._player_action)
        self._round += 1
        return x.Get_enemy_actions()
        
    def Recieve_player_action(self, action):
        self._player_action = action
        self._Combat_loop()

    def _Check_health(self):
        for actor in self._actors:
            print(f"{actor}: {actor.Get_health()}")
            if actor.Get_health() <= 0:
                if actor.Get_name() == "Player":
                    return -1
                else:
                    return 1
        return 0

    def _Round_outcome(self):
        pub.sendMessage("Rescource_update", health = self._actors[self._player_index].Get_health())

    def _Draw_action(self, enemy_action):
        pub.sendMessage("Fight_animate", player_action = self._player_action.Get_name(), enemy_action = enemy_action[0].Get_name(), enemy = self._actors[0].Get_name())

class Round():
    def __init__(self, number, actors, player_index, player_action):
        self._number = number
        enemies = actors.copy()
        enemies.pop(player_index)
        self._enemy_actions = []
        self._Execute_player_action(player_action,actors[player_index],enemies)
        self._Calc_enemy_action(enemies, actors[player_index])
    
    def _Calc_enemy_action(self, enemies, player):
        for enemy in enemies:
            enemy_action = ran.choice(enemy.Get_action_list())
            self._enemy_actions.append(enemy_action)
            match enemy_action.Get_name():
                case "attack": enemy_action.Use_action(player)
                case "block": enemy_action.Use_action()
                case "heal":  enemy_action.Use_action(enemy)

    def _Execute_player_action(self, action, player, enemies):
        match action.Get_name():
            case "attack": action.Use_action(enemies[0])
            case "block": action.Use_action()
            case "item": action.Use_action(player) 

    def Get_enemy_actions(self):
        return self._enemy_actions