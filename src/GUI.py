from abc import ABC, abstractmethod
from Messager import Subscriber
import tkinter as tk
from tkinter import messagebox 
from tkinter import ttk
import random as ran
from functools import partial

class BaseWindow(ABC):
    @abstractmethod
    def __init__(self, details):
        self._mq_details = details
        self.root = tk.Tk()

    #@abstractmethod
    def _Send_message(self):
        pass

    @abstractmethod
    def Draw_window(self):
        pass

    def Update_navigation_bar(self):
        pass

    def Update_rescourse_meters(self):
        pass

class Map(BaseWindow):
    def __init__(self, details):
        self._map = self.Gen_map()
        self._floors = len(self._map)
        self._player_pos = [[0],[0]]
        super().__init__(details)

    def Draw_window(self):
            self.root.geometry("1000x500")
            canvas = tk.Canvas(self.root, width=1000, height=500)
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
            button_items = tk.Button(self.root, text="Items")
            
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
        pass

    def _Draw_menu(self):
        menu_window = tk.Toplevel()
        menu_window.title("Menu")

        exit_button = tk.Button(menu_window, text= "Exit", command= self.root.destroy)
        close_button = tk.Button(menu_window, text= "Close", command= menu_window.destroy)
        exit_button.pack()
        close_button.pack()

    def _Draw_event_pop_up(self, node):
        messagebox.showinfo(node.Get_event(), f"Event {node.Get_event()} triggered")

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
        print(coord_list)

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
    


class Fight(BaseWindow):
    def __init__(self, details):
        super().__init__(details)

    def Animate_player(self):
        pass

    def Animate_mobs(self):
        pass

class Iventory(BaseWindow):
    def __init__(self, details):
        super().__init__(details)

    def Update_items(self):
        pass


test = Map(1)
print(test._floors)
test.Draw_window()