from pubsub import pub
import random as ran

class Fight():
    '''
    Class to manage the fights
    '''
    def __init__(self):
        self._actors = None #saves all involved actors. Passed on from the event System
        self._round = 0
        self._outcome = None
        self._player_action = None #Passed from the Fight GUI
        self._player_index = None #This saves having to recalculate the position of the player in the actor list
        self._Topic_subscribe()

    def _Topic_subscribe(self):
        pub.subscribe(self._Setup_fight, "Fight_Setup") 
        pub.subscribe(self.Recieve_player_action, "Fight_player_action")
        

    '''
    This Method sets fights. Called from the event System via PubSub
    '''
    def _Setup_fight(self, actors):
        self._actors = actors
        player = [player for player in self._actors if "Player" == player.Get_name()] #Searching for player in the actor list to
        self._player_index = self._actors.index(player[0])  #save the playe index in the next step
        pub.sendMessage("Fight_call", enemy = actors[0].Get_name()) #Call the GUI to start the Fight screen

    '''
    This is where the combat is calculated
    '''
    def _Combat_loop(self):
        enemy_actions = self._Next_round()
        self._Round_outcome()
        self._Draw_action(enemy_actions)

        #This next block makes sure if the fight is over or not and sends the appropriate result via PubSub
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
    '''
    Thos class reprisents one combat round.
    '''
    def __init__(self, number, actors, player_index, player_action):
        self._number = number
        enemies = actors.copy() #Copies the actors list. Important this is a copy and not an assign so the next step can savely revome the player-
        enemies.pop(player_index) #Remove the player so a list with only mobs remains
        self._enemy_actions = []
        self._Execute_player_action(player_action,actors[player_index],enemies) #Players actions get caculated first
        self._Calc_enemy_action(enemies, actors[player_index]) #Mobs come seconds
    
    def _Calc_enemy_action(self, enemies, player):
        for enemy in enemies: #All enemies in the actionlist get to do their action
            enemy_action = ran.choice(enemy.Get_action_list()) #the action is chosen randomly from the list of actions each mob has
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