import tkinter as tk
from tkinter import ttk

LARGEFONT = ("Verdana", 35)

with open("graphs.txt") as graphs_list:
    graphs = graphs_list.readlines()
    # Primeiro de tudo, vc precisa selecionar o usuário
# então, pode criar usuário com alguns elementos
# para cada usuário, deve ter o nome do usuário, obviamente. E tb o token.

# SELECIONAR USUÁRIO
username = input("Type your Pixela username: ")
token = input("Type your Pixela token: ")


# ok eu preciso fazer o seguinte:
# vc tem ue ter um menu onde seleciona os gráficos que estão disponíveis
# como vai selecionar?
# primeiro, deve ter uma lista
# já sie pode fazer uma lista meesmo, cada item eh um dicionário onde vc tem 'nome': {nome}, 'id':{id}
# então, basicamente, você tem que criar um dicionário com essas keywords, mas os values são vazios
# então, crie uma lista onde vai dar append nesse dicionário
# mas antes disso, pode fazer um for loop para verificar os IDs
# se tiver o mesmo ID, não faz o append ae mostra msg de erro dizendo que já ta la

with open(file="graphs.txt", mode="a") as graphs_list:
    current_graph = []
    current_graph_dict = {"name": None, "id": None}
    graph_name = input("What is your graph's name? ")
    graph_id = input("What is your graph's id? ")
    current_graph_dict["name"] = graph_name
    current_graph_dict["id"] = graph_id
    current_graph.append(current_graph_dict)
    print(current_graph[0])
    graphs_list.write(f"{current_graph[0]['name']}: {current_graph[0]['id']}")

class TkinterApp(tk.Tk):
    def __init__(self, *args, **kwargs):

        tk.Tk.__init__(self, *args, **kwargs)

        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        for F in (StartPage, Page1, Page2):
            frame = F(container, self)

            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(StartPage)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()

class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        label = ttk.Label(self, text="Startpage", font=LARGEFONT)
        label.grid(row=0, column=4, padx=10, pady=10)

        button1 = ttk.Button(self, text="Page1", command=lambda: controller.show_frame(Page1))
        button1.grid(row=1, column=1, padx=10, pady=10)

        button2 = ttk.Button(self, text="Page 2", command=lambda: controller.show_frame(Page2))
        button2.grid(row=2, column=1, padx=10, pady=10)

class Page1(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = ttk.Label(self, text="Page1", font=LARGEFONT)
        label.grid(row=0, column=4, padx=10, pady=10)

        button1 = ttk.Button(self, text="StartPage", command=lambda: controller.show_frame(StartPage))
        button1.grid(row=1, column=1, padx=10, pady=10)

        button2 = ttk.Button(self, text="Page 2", command=lambda: controller.show_frame(Page2))
        button2.grid(row=2, column=1, padx=10, pady=10)

class Page2(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        label = ttk.Label(self, text="Page 2", font=LARGEFONT)
        label.grid(row=0, column=4, padx=10, pady=10)

        button1 = ttk.Button(self, text="Page 1", command=lambda: controller.show_frame(Page1))
        button1.grid(row=1, column=1, padx=10, pady=10)

        button2 = ttk.Button(self, text="StartPage", command=lambda: controller.show_frame(StartPage))
        button2.grid(row=2, column=1, padx=10, pady=10)

app = TkinterApp()
app.mainloop()
