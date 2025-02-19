import pandas as pd
import numpy as np

que_saco = pd.DataFrame({
    'incômodos': ['meu pai', 'falta de dinheiro', 'tristeza', 'estresse', 'vida no rj', 'falta de diligência'],
    'categoria': ['família', 'finanças', 'emocional', 'emocional', 'externo', 'motivação']
})

print(que_saco)

componentes_meu pai = pd.DataFrame({
    'problema': ['meu pai'],
    'categoria': ['família'],
    'componentes': [['me sinto mal', 'incompatibilidade', 'negligência - vó', 'julgamento por parte dele', 'sem noção']]
})

print(componentes)