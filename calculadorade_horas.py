# @title

import ipywidgets as widgets
from IPython.display import display, clear_output
import matplotlib.pyplot as plt
import numpy as np


planos = {
    '100': {'mensalidade': 49.90, 'diario': 1.66, 'cor': 'coral'},
    '200': {'mensalidade': 69.90, 'diario': 2.33, 'cor': 'coral'},
    '300': {'mensalidade': 79.90, 'diario': 2.66, 'cor': 'lightgreen'},
    '400': {'mensalidade': 89.90, 'diario': 2.99, 'cor': 'lightblue'},
    '600': {'mensalidade': 99.90, 'diario': 3.33, 'cor': 'gold'}
}


plano_dropdown = widgets.Dropdown(
    options=[('100Megas','100'),('200Megas', '200'), ('300Megas', '300'), ('400Megas', '400'), ('600Megas', '600')],
    value='200',
    description='Plano:',
    disabled=False,
    style={'description_width': 'initial'}
)

horas_slider = widgets.IntSlider(
    value=0,
    min=0,
    max=720,  # Até 30 dias (720 horas)
    step=1,
    description='Horas sem conexão:',
    disabled=False,
    continuous_update=True,
    orientation='horizontal',
    readout=True,
    readout_format='d',
    style={'description_width': 'initial'}
)

calcular_button = widgets.Button(
    description='Calcular Desconto',
    button_style='success',
    tooltip='Clique para calcular o desconto'
)


box_layout = widgets.Layout(display='flex', flex_flow='column', align_items='stretch', width='80%')
output = widgets.Output()


print("⚡ CALCULADORA DE DESCONTO - HORAS SEM CONEXÃO ⚡")
print("Selecione seu plano e informe as horas sem conexão para calcular o desconto")
print("="*70)


def calcular_desconto(plano, horas):
    valor_diario = planos[plano]['diario']
    valor_mensal = planos[plano]['mensalidade']
    dias_sem_conexao = horas / 24
    desconto = valor_diario * dias_sem_conexao
    valor_a_pagar = max(0, valor_mensal - desconto)

    return {
        'valor_mensal': valor_mensal,
        'valor_diario': valor_diario,
        'dias_sem_conexao': dias_sem_conexao,
        'desconto': desconto,
        'valor_a_pagar': valor_a_pagar
    }


def exibir_resultados(plano, horas, resultados):
    with output:
        clear_output(wait=True)


        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))


        labels = ['Valor a Pagar', 'Desconto']
        sizes = [resultados['valor_a_pagar'], resultados['desconto']]
        colors = ['lightblue', 'lightcoral']
        explode = (0.1, 0)

        ax1.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
                shadow=True, startangle=90)
        ax1.axis('equal')
        ax1.set_title('Distribuição do Valor')


        categorias = ['Mensalidade', 'Desconto', 'A Pagar']
        valores = [resultados['valor_mensal'], resultados['desconto'], resultados['valor_a_pagar']]
        cores = ['lightblue', 'lightcoral', 'lightgreen']

        bars = ax2.bar(categorias, valores, color=cores)
        ax2.set_ylabel('Valor (R$)')
        ax2.set_title('Valores em Reais')


        for bar, valor in zip(bars, valores):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'R$ {valor:.2f}', ha='center', va='bottom')

        plt.tight_layout()
        plt.show()


        print("\n" + "="*70)
        print("DETALHES DO CÁLCULO")
        print("="*70)
        print(f"Plano: {plano}Megas")
        print(f"Mensalidade normal: R$ {resultados['valor_mensal']:.2f}")
        print(f"Valor diário: R$ {resultados['valor_diario']:.2f}")
        print(f"Horas sem conexão: {horas}h")
        print(f"Dias equivalentes: {resultados['dias_sem_conexao']:.2f} dias")
        print(f"Desconto calculado: R$ {resultados['desconto']:.2f}")
        print(f"Valor a pagar: R$ {resultados['valor_a_pagar']:.2f}")
        print("="*70)


def on_calcular_clicked(b):
    plano = plano_dropdown.value
    horas = horas_slider.value
    resultados = calcular_desconto(plano, horas)
    exibir_resultados(plano, horas, resultados)


calcular_button.on_click(on_calcular_clicked)


display(widgets.VBox([plano_dropdown, horas_slider, calcular_button], layout=box_layout))
display(output)


def on_value_change(change):
    if change['type'] == 'change' and change['name'] == 'value':
        plano = plano_dropdown.value
        horas = horas_slider.value
        resultados = calcular_desconto(plano, horas)
        exibir_resultados(plano, horas, resultados)

plano_dropdown.observe(on_value_change)
horas_slider.observe(on_value_change)


resultados_iniciais = calcular_desconto(plano_dropdown.value, horas_slider.value)
exibir_resultados(plano_dropdown.value, horas_slider.value, resultados_iniciais)