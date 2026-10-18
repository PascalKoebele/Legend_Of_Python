from abc import ABC, abstractmethod
from pubsub import pub
import tkinter as tk
import random as ran
from functools import partial


class Map():
    def __init__(self, details):
        self._map = self.Gen_map()
        self._floors = len(self._map)
        self._player_pos = [[0],[0]]
        self.root = tk.Tk()
        self._Topic_subscribe()

    def _Topic_subscribe(self):
        pub.subscribe(self._Draw_menu, "Menu")
        pub.subscribe(self._Open_window, "Map_call")

    def Draw_window(self):
            self.root.geometry("1000x500")
            self.root.title("Map")
            canvas = tk.Canvas(self.root, width=1000, height=400)
            canvas.pack()

            
            for i in self._map:
                action_with_arg = partial(self._On_event_clicked, i)
                button_node = tk.Button(self.root, text=i.Get_event(), command= action_with_arg)
                i.Set_tk_id(button_node)
                x = i.Get_x()
                y = i.Get_y()
                button_node.place(x=x,y=y)

            con = Connection()

            con.Generate_connections(canvas,self._map)

            button_menu = tk.Button(self.root, text="Menu", command=self._On_menu_clicked)
            button_items = tk.Button(self.root, text="Items", command=self._On_item_clicked)
            
            button_menu.pack()
            button_items.pack()

            self.root.mainloop()

    def Gen_map(self):
        
        scale_factor = 50
        
        coord_list = [[1.5 * scale_factor,0]]
        node_list = [Node( coord_list[0], "Start", False)]
        events_list = ["Fight", "Find", "Heal"]

        for y in range(1,5):
            for x in range(0,4):
                coord_list.append([x * scale_factor, y  * scale_factor])
        for i in range(1, len(coord_list)):
            node = Node(coord_list[i], ran.choice(events_list), False)
            node_list.append(node)
        return node_list

    def _On_event_clicked(self, node):
        self._Draw_event_pop_up(node)
        
        node.Been_Explored()
        self._Update_node(node)

    def _On_menu_clicked(self):
        self._Draw_menu()

    def _On_item_clicked(self):
        pub.sendMessage('Inventory_call')
        self.root.withdraw()

    def _Open_window(self):
        self.root.deiconify()

    def _Draw_menu(self):
        menu_window = tk.Toplevel()
        menu_window.title("Menu")

        exit_button = tk.Button(menu_window, text= "Exit", command= self.root.destroy)
        close_button = tk.Button(menu_window, text= "Close", command= menu_window.destroy)
        
        close_button.pack()
        exit_button.pack()

    def _Draw_event_pop_up(self, node):
        event_window = tk.Toplevel()
        event_window.title("Event")

        event_text = tk.Label(event_window, text= f"Event {node.Get_event()} triggered")
        close_button = tk.Button(event_window, text= "Close", command= event_window.destroy)
        
        event_text.pack()
        close_button.pack()

    def _Update_node(self, node):
        node.tk_id.configure(state= tk.DISABLED, bg = "green")  
        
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
    def Generate_connections(self, canvas, node_list):
        for i in range(1,5):
            canvas.create_line(node_list[0].Get_x(), node_list[0].Get_y(),node_list[i].Get_x(), node_list[i].Get_y(),)

        coord_list = []
        for i in node_list:
            coord_list.append([i.Get_x(),i.Get_y()])
        coord_list.pop(0)
        coord_list = self.quick_sort(coord_list)

        for i in range(1, len(coord_list)-1):
            x_1 = coord_list[i][0]
            y_1 = coord_list[i][1]
            x_2 = x_1
            y_2 = y_1
            if i != len(coord_list):
                x_2 = coord_list[i+1][0] 
                y_2 = coord_list[i+1][1]
            canvas.create_line(x_1, y_1, x_2, y_2)

    # Code from GeeksForGeeks. URL:https://www.geeksforgeeks.org/dsa/python-program-for-quicksort/
    def quick_sort(self, arr):
        if len(arr) <= 1:
            return arr
        pivot = arr[0]
        left = [x for x in arr[1:] if x < pivot]
        right = [x for x in arr[1:] if x >= pivot]
        return self.quick_sort(left) + [pivot] + self.quick_sort(right)
    
class Fight():
    def __init__(self, details):
        super().__init__(details, "Fight")

    def Animate_player(self):
        pass

    def Animate_mobs(self):
        pass

class Iventory():
    def __init__(self, details):
        self.root = None
        self._MAX_ROWS = 3
        self._MAX_COLLUMNS = 3
        self.drawn = False
        self._slots = []
        self._inventory = [None] * (self._MAX_ROWS * self._MAX_COLLUMNS)
        self._Topic_subscribe()

    def _Topic_subscribe(self):
        pub.subscribe(self._Draw_call, "Inventory_call")

    def _Draw_call(self):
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

            action_with_arg = partial(self._On_item_clicked, i)
            self._slots .append(tk.Button(Inventory_window, command=action_with_arg))
            self._slots[i].grid(row=current_row, column=current_collumn,sticky="NSEW")

            current_collumn += 1

        button_menu = tk.Button(Inventory_window, text="Menu", command=self._On_menu_clicked)
        button_map = tk.Button(Inventory_window, text="Map", command=self._On_map_clicked)

        tk.Grid.rowconfigure(Inventory_window, self._MAX_ROWS + 1,weight=1)
        button_menu.grid(row=self._MAX_ROWS + 1, column=0,sticky="NSEW")
        button_map.grid(row=self._MAX_ROWS + 1, column=1,sticky="NSEW")
        self.drawn = True

    def _On_item_clicked(self, button_index):
        item = self._inventory[button_index]
        pub.sendMessage("Item")
        self._inventory[button_index] = None

    def _On_menu_clicked(self):
        pub.sendMessage("Menu")

    def _On_map_clicked(self):
        pub.sendMessage("Map_call")
        self.root.withdraw()




test = Iventory(1)
map_test = Map(1)

map_test.Draw_window()