import tkinter as tk

# ********************* LÓGICA
def dsr_calc():
    if hora_entry.get() == "":
        hora = 0
    else:
        hora = int(hora_entry.get())
        hora *= 60
    if minuto_entry.get() == "":
        minuto = 0
    else:
        minuto = int(minuto_entry.get())

    hora_minuto_float = (hora + minuto) / 60
    valor_hraula = float(valor_hraula_entry.get())
    dias_uteis = int(dias_uteis_entry.get())
    domingos_feriados = int(domingos_feriados_entry.get())
    total_dsr = (hora_minuto_float / dias_uteis) * domingos_feriados * valor_hraula
    print(total_dsr)
    resultado = tk.Label(text=f"R${total_dsr:.2f}")
    resultado.place(x=0, y=150)

# ********************* INTERFACE
root = tk.Tk()
root.config(width=560, height=250, padx=20, pady=20)
root.title("CALCULADORA DE DESCANSO SEMANAL REMUNERADO PARA HORISTAS")

hora_minuto_lbl = tk.Label(text="Total de horas trabalhadas no mês")
hora_minuto_lbl.place(x=80, y=-5)

hora_minuto_lbl_exemplo = tk.Label(text="[hora:minuto ou hora. Exemplo 120:35 ou 200]")
hora_minuto_lbl_exemplo.place(x=80, y=10)

hora_entry = tk.Entry(width=5)
hora_entry.place(x=0, y=0)

dois_pontos_lbl = tk.Label(text=":")
dois_pontos_lbl.place(x=33, y=0)

minuto_entry = tk.Entry(width=5)
minuto_entry.place(x=40, y=0)

valor_label = tk.Label(text="Valor da hora. [Apenas valor separado por ponto. Exemplo: 30.50 ou 23]")
valor_label.place(x=40, y=35)
valor_hraula_entry = tk.Entry(width=5)
valor_hraula_entry.place(x=0, y=35)

dias_uteis_label = tk.Label(text="Total de dias úteis neste mês")
dias_uteis_label.place(x=40, y=60)
dias_uteis_entry = tk.Entry(width=5)
dias_uteis_entry.place(x=0, y=60)

domingos_feriados_label = tk.Label(text="Total de domingos e feriados")
domingos_feriados_label.place(x=40, y=85)
domingos_feriados_entry = tk.Entry(width=5)
domingos_feriados_entry.place(x=0, y=85)

calcular_btn = tk.Button(text="Calcular", highlightthickness=0, width=20, command=dsr_calc)

calcular_btn.place(x=0, y=115)

formula_lbl = tk.Label(text="Fórmula DSR: \n(total de horas trabalhadas / total de dias úteis) * total de domingos e feriados * valor da hora")

formula_lbl.place(x=0, y=175)


root.mainloop()
