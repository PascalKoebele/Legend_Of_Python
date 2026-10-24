from abc import ABC, abstractmethod
from pubsub import pub
import tkinter as tk
import random as ran
from functools import partial

class Manager():
    def __init__(self): 
        self._fight = Fight()
        self._inventory = Inventory()
        self._map = Map()
        self._Start()

    def _Start(self):
        self._map.Draw_window()

class Map():
    def __init__(self):
        self._event_list = ["Fight", "Find", "Heal"]
        self._MAX_COLLUMNS = 9
        self._MAX_ROWS = 10
        self._map = self.Gen_map()
        self._player_pos = [[0],[0]]
        self._health_text = None
        self.root = tk.Tk()
        self._Topic_subscribe()

    def _Topic_subscribe(self):
        pub.subscribe(self._Draw_menu, "Menu")
        pub.subscribe(self._Open_window, "Map_call")
        pub.subscribe(self._Update_rescourses, "Rescource_update")
        pub.subscribe(self._Draw_gamer_over, "Map_gamer_over")

    def Draw_window(self):
            def xor(a,b):
                return (not a and b) or (a and not b)
            RESULOTION_X = 1000
            RESULOTION_Y = int(RESULOTION_X/2)
            

            self.root.geometry(f"{RESULOTION_X}x{RESULOTION_Y}")
            self.root.title("Map")
            canvas = tk.Canvas(self.root, width=RESULOTION_X, height=RESULOTION_Y)            

            current_row = 0
            current_collumn = 1
                
            button_list = []
            
            
            for i in self._map:
                action_with_arg = partial(self._On_event_clicked, i)
                tk.Grid.rowconfigure(self.root, current_row,weight=2)
                tk.Grid.columnconfigure(self.root, current_collumn,weight=2)
                if current_collumn%self._MAX_COLLUMNS == 0:
                        current_row += 1
                        current_collumn = 0
                if xor(current_row != 0, current_row == self._MAX_ROWS):
                    button_collumn = current_collumn
                    current_collumn += 1
                    state="disabled"
                else:
                    button_collumn = int(self._MAX_COLLUMNS/2)
                    state = "normal"
                    if current_row == self._MAX_ROWS:
                        state = "disabled"                    
                    current_row += 1
                    current_collumn = 0
                button_node = tk.Button(self.root, text=i.Get_event(), state=state, command= action_with_arg)
                button_node.grid(row=current_row, column=button_collumn)
                i.Set_tk_id(button_node)
                button_list.append(button_node)
                
            self._health_text = tk.StringVar()
            recsource_health = tk.Label(self.root, textvariable=self._health_text)
            button_menu = tk.Button(self.root, text="Menu", command=self._On_menu_clicked)
            button_items = tk.Button(self.root, text="Items", command=self._On_item_clicked)
            
            button_menu.grid(row=current_row + 1, column=0,sticky="NSEW")
            button_items.grid(row= current_row + 1, column=1,sticky="NSEW")
            recsource_health.grid(row= current_row +1, column=self._MAX_COLLUMNS,sticky="NSEW")
            canvas.grid(row=0, column=0,rowspan =current_row, columnspan=self._MAX_COLLUMNS, sticky="NSEW")

            con = Connection()
            con.Generate_connections(canvas, self._MAX_COLLUMNS, self._MAX_ROWS)

            self.root.mainloop()

    def _Update_rescourses(self, health):
        self._health_text.set(health)

    def Gen_map(self):
        
        scale_factor = 50
        
        coord_list = [[1.5 * scale_factor,0]]
        node_list = [Node( coord_list[0], "Start", False)]
        for y in range(1, self._MAX_ROWS -1):
            for x in range(0,self._MAX_COLLUMNS):
                coord_list.append([x * scale_factor, y  * scale_factor])
        for i in range(1, len(coord_list)):
            node = Node(coord_list[i], ran.choice(self._event_list), False)
            node_list.append(node)

        coord_list.append([1.5 * scale_factor,self._MAX_ROWS])
        node_list.append(Node( coord_list[len(coord_list)-1], "Boss", False))
        return node_list

    def _On_event_clicked(self, node):
        self._Draw_event_pop_up(node)
        self._Hide_window()
        pub.sendMessage("Events", event = node.Get_event())
        node.Been_Explored()
        self._Update_node(node)

    def _On_menu_clicked(self):
        self._Draw_menu()

    def _On_item_clicked(self):
        pub.sendMessage('Inventory_call', prev = "Map")
        self._Hide_window()

    def _Open_window(self):
        self.root.deiconify()

    def _Hide_window(self):
        self.root.withdraw()

    def _Draw_menu(self):
        menu_window = tk.Toplevel()
        menu_window.title("Game Over")

        exit_button = tk.Button(menu_window, text= "Exit", command= self.root.destroy)
        
        exit_button.pack()

    def _Draw_event_pop_up(self, node):
        event_window = tk.Toplevel()
        event_window.title("Event")

        event_text = tk.Label(event_window, text= f"Event {node.Get_event()} triggered")
        
        event_text.pack()

        event_window.after(1000, event_window.destroy)

    def _Update_node(self, node):
        def xor(a,b):
            return (not a and b) or (a and not b)
        node.tk_id.configure(state= tk.DISABLED, bg = "green")
        node_index = self._map.index(node)
        is_in_last_row = ((self._MAX_ROWS-3)*self._MAX_COLLUMNS +1) <= node_index
        if xor(node_index > 0,  is_in_last_row):
            new_node = self._map[(node_index + self._MAX_COLLUMNS)]
            new_node.tk_id.configure(state= tk.NORMAL)
        elif is_in_last_row: 
            new_node = self._map[-1]
            new_node.tk_id.configure(state= tk.NORMAL)
        else:
            for i in range(1,self._MAX_COLLUMNS+1):
                new_node = self._map[i]
                new_node.tk_id.configure(state= tk.NORMAL)

    def _Draw_gamer_over(self, win):
        gamer_over_window = tk.Toplevel()
        gamer_over_window.title("Menu")
        gamer_over_window.geometry("500x500")
        if win:
            window_text = "You won"
            label_text = "Congradulations you beat the boss."
        else:
            window_text = "You lost"
            label_text = "Game over, you died."
        gamer_over_window.title(window_text)

        exit_button = tk.Button(gamer_over_window, text= "Exit", command= self.root.destroy)
        gamer_over_text = tk.Label(gamer_over_window, text= label_text)
    
        gamer_over_text.pack()
        exit_button.pack()
        gamer_over_window.after(2000,self.root.destroy)
        
class Node():
    def __init__(self, pos, event, explored):
        self.tk_id = None
        self._pos = pos
        self._event = event
        self._explored = explored

    def Set_tk_id(self, tk_Object):
        self.tk_id = tk_Object

    def Get_x(self):
        return self._pos[0]
    
    def Get_y(self):
        return self._pos[1]

    def Get_event(self):
        return self._event

    def Been_Explored(self):
        self._explored = True
    
class Connection():
    def Generate_connections(self, canvas, MAX_COLLUMN, MAX_ROW):
        root = canvas.master
        coord_list = []
        coord_dic = {}
        root.update()
        for child in root.children.values():
            x1 = child.winfo_rootx()-root.winfo_rootx()
            y1 = child.winfo_rooty()-root.winfo_rooty()
            x2 = x1+ child.winfo_width()/2
            y2 = y1+ child.winfo_height()/2
            coord_list.append([x2,y2])
            coord_dic.update({child: [x2,y2]})

        coord_list.pop(0)
        for i in range(0,3):
            coord_list.pop()

        for i in range(1,MAX_COLLUMN+1):
                canvas.create_line(coord_list[0][0], coord_list[0][1], coord_list[i][0], coord_list[i][1])
                
        for i in range(1,len(coord_list) - MAX_ROW):
            canvas.create_line(coord_list[i][0], coord_list[i][1], coord_list[i+MAX_COLLUMN][0], coord_list[i+MAX_COLLUMN][1])

        
        for i in coord_list[len(coord_list)-(MAX_ROW):]:
            canvas.create_line(i[0], i[1], coord_list[-1][0], coord_list[-1][1])
           
class Fight():
    def __init__(self):
        self.root = None
        self._MAX_ACTION_ROWS = 2
        self._MAX_ACTION_COLLUMNS = 3
        self.drawn = False
        self._health_text = None
        self._slots = []
        self._images = []
        self._canvas = []
        self._actions = [None] * (self._MAX_ACTION_ROWS * self._MAX_ACTION_COLLUMNS)
        self._Topic_subscribe()
        pub.sendMessage("Player_action_update")

    def _Topic_subscribe(self):
        pub.subscribe(self._Draw_call, "Fight_call")
        pub.subscribe(self._Action_update, "Fight_update")
        pub.subscribe(self._Update_rescourses, "Rescource_update")
        pub.subscribe(self._Fight_Outcome,"Fight_outcome")
        pub.subscribe(self.Animate_fight, "Fight_animate")

    def _Draw_call(self, enemy):
        if self.drawn == False:
            self.Draw_window(enemy)
        else:
            self._Open_window()
            mob_image = tk.PhotoImage(file=f"Pictures/{enemy}_idle.png")
            self._images[3] = mob_image
            self.Animate_fight("idle","idle",enemy)

    def _Open_window(self):
        self.root.deiconify()

    def Draw_window(self, enemy):
        Fight_window = tk.Toplevel()
        self.root = Fight_window
        RESULOTION_X = 1000
        RESULOTION_Y = int(RESULOTION_X/2)
        MAX_COLLUMNS = 3

        Fight_window.geometry(f"{RESULOTION_X}x{RESULOTION_Y}")
        Fight_window.title("Fight")
        tk.Grid.rowconfigure(Fight_window, 0,weight=10)
        
        player_image = tk.PhotoImage(file="Pictures/Player_idle.png")
        mob_image = tk.PhotoImage(file=f"Pictures/{enemy}_idle.png")
        canvas_player = tk.Label(Fight_window, image=player_image)
        canvas_mob = tk.Label(Fight_window, image=mob_image) 
        self._canvas.append(canvas_player)
        self._canvas.append(canvas_mob)
        canvas_player.grid(row=0, column=0, sticky="NSEW")
        canvas_mob.grid(row=0, column=MAX_COLLUMNS, sticky="NSEW")
        self._images.append(player_image)
        self._images.append(player_image)
        self._images.append(mob_image)        
        self._images.append(mob_image)
        
        current_row = 0
        current_collumn = 0
        for i in range(0, len(self._actions)):
            if current_collumn%MAX_COLLUMNS == 0:
                current_row += 1
                current_collumn = 0
                tk.Grid.rowconfigure(Fight_window, current_row,weight=1)
            tk.Grid.columnconfigure(Fight_window, current_collumn,weight=1)
            action_with_arg = partial(self._On_action_clicked, i)
            text = ""
            if self._actions[i] != None:
                text = self._actions[i].Get_name()
            self._slots .append(tk.Button(Fight_window, text= text, command=action_with_arg))
            self._slots[i].grid(row=current_row, column=current_collumn,sticky="NSEW")
            current_collumn += 1
        self._health_text = tk.StringVar()
        recsource_health = tk.Label(self.root, textvariable=self._health_text)
        button_menu = tk.Button(Fight_window, text="Menu", command=self._On_menu_clicked)
        
        tk.Grid.rowconfigure(Fight_window, 1,weight=1)
        button_menu.grid(row= current_row + 1, column=0,sticky="NSEW")
        recsource_health.grid(row= current_row +1, column= 3,sticky="NSEW")
        self.drawn = True

    def _Update_rescourses(self, health):
        self._health_text.set(health)

    def _On_menu_clicked(self):
        pub.sendMessage("Menu")

    def _On_action_clicked(self, button_index):
        player_action = self._actions[button_index]
        pub.sendMessage("Fight_player_action", action= player_action)

    def _Action_update(self, action_list):
        self._actions = action_list

    def _Fight_Outcome(self, win, boss):
        if win and boss:
            pub.sendMessage("Map_gamer_over", win = True)
        elif win:
            self._Draw_victory()
        else:
            self._Draw_game_over()

    def _Draw_victory(self):
        self._Draw_outcome_window("won")
        pub.sendMessage("Map_call")

    def _Draw_outcome_window(self, text):
        def close_all_windows(window):
            self.root.withdraw()
            window.destroy()
        
        outcome_window = tk.Toplevel()
        outcome_window.title(f"You {text}")

        action_with_arg = partial(close_all_windows, outcome_window)
        outcome_text = tk.Label(outcome_window, text= f"You {text} the fight")
        outcome_text.pack()
        outcome_window.after(1000, action_with_arg)

    def _Draw_game_over(self):
        self._Draw_outcome_window("lost")
        pub.sendMessage("Map_gamer_over", win = False)

    def Animate_fight(self, player_action, enemy_action, enemy):
        self.Animate_player(player_action)
        self.Animate_mobs(enemy_action,enemy)

    def Animate_player(self, action):
        try:
            player_image = tk.PhotoImage(file=f"Pictures/Player_{action}.png")
            
        except:
            player_image = tk.PhotoImage(file=f"Pictures/Player_idle.png")

        self._canvas[0].config(image=player_image)
        self._images[0] = player_image

        player_image2 = self._images[1]
        self.root.after(500, lambda: self._canvas[0].config(image=player_image2))
           

    def Animate_mobs(self, enemy_action , enemy):
        action = enemy_action
        try:
            mob_image = tk.PhotoImage(file=f"Pictures/{enemy}_{action}.png")
            
        except:
            mob_image = tk.PhotoImage(file=f"Pictures/Unknown.png")
        self._canvas[1].config(image=mob_image)
        self._images[2] = mob_image

        mob_image2 = self._images[3]
        self.root.after(500, lambda: self._canvas[1].config(image=mob_image2))
        
class Inventory():
    def __init__(self):
        self.root = None
        self._MAX_ROWS = 3
        self._MAX_COLLUMNS = 3
        self.drawn = False
        self._prev = None
        self._slots = []
        self._inventory = [None] * (self._MAX_ROWS * self._MAX_COLLUMNS)
        self._Topic_subscribe()

    def _Topic_subscribe(self):
        pub.subscribe(self._Draw_call, "Inventory_call")
        pub.subscribe(self._Inventory_update, "Inventory_update")
        #pub.subscribe(self._Update_rescourses, "Rescource_update")

    def _Draw_call(self, prev):
        self._prev = prev
        if self.drawn == False:
            self.Draw_window()
        else:
            self._Open_window()

    def _Open_window(self):
            self.root.deiconify()

    def Draw_window(self):
        Inventory_window = tk.Toplevel()
        self.root = Inventory_window
        RESULOTION = 600
        Inventory_window.geometry(f"{RESULOTION}x{RESULOTION}")                
        Inventory_window.title("Inventory")

        current_row = 0
        current_collumn = 0
        for i in range(0, self._MAX_ROWS*self._MAX_COLLUMNS):
            if current_collumn%self._MAX_COLLUMNS == 0:
                current_row += 1
                current_collumn = 0
                tk.Grid.rowconfigure(Inventory_window, current_row,weight=2)
            tk.Grid.columnconfigure(Inventory_window, current_collumn,weight=2)

            text = ""
            if self._inventory[i] != None:
                text = self._inventory[i].Get_name()
            action_with_arg = partial(self._On_item_clicked, i)
            self._slots .append(tk.Button(Inventory_window, text=text, command=action_with_arg))
            self._slots[i].grid(row=current_row, column=current_collumn,sticky="NSEW")

            current_collumn += 1

        button_menu = tk.Button(Inventory_window, text="Menu", command=self._On_menu_clicked)
        button_map = tk.Button(Inventory_window, text="Back", command=self._On_map_clicked)

        tk.Grid.rowconfigure(Inventory_window, self._MAX_ROWS + 1,weight=1)
        button_menu.grid(row=self._MAX_ROWS + 1, column=0,sticky="NSEW")
        button_map.grid(row=self._MAX_ROWS + 1, column=1,sticky="NSEW")
        self.drawn = True

    def _On_item_clicked(self, button_index):
        item = self._inventory[button_index]
        if item != None:
            pub.sendMessage("Player_use_item", item = item)
            self._Inventory_update(button_index, "delete")

    def _On_menu_clicked(self):
        pub.sendMessage("Menu")

    def _On_map_clicked(self):
        pub.sendMessage(f"{self._prev}_call")
        self.root.withdraw()

    def _Inventory_update(self, item, change):
        match change:
            case "add":
                replace_index = 0
                if None not in self._inventory:
                    item_pop_up = tk.Toplevel()
                    item_pop_up.title("No space")
                    text = tk.Label(item_pop_up, text=f"No more space in the Iventory for {item.Get_name()}. Choose a slot discard.")
                    text.pack()
                    buttons = []
                    v = tk.IntVar()
                    for i in range(0,len(self._inventory)):
                        buttons.append(tk.Radiobutton(item_pop_up, text=self._inventory[i].Get_name(), variable=v, value=i))
                        buttons[i].pack()

                    close_button = tk.Button(item_pop_up, text= "Close", command= item_pop_up.destroy)
                    close_button.pack()
                    item_pop_up.wait_window()

                    replace_index = v.get()
                    
                else:
                    replace_index = self._inventory.index(None)
                self._inventory[replace_index] = item
                if self.drawn:
                    self._slots[replace_index].config(text = self._inventory[replace_index].Get_name())

            case "delete":
                self._inventory[item] = None
                if self.drawn:
                    self._slots[item].config(text = "")