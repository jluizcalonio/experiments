# Deus da Cidade (protótipo sandbox)

Protótipo de jogo de simulação narrativa onde você encarna uma divindade e disputa domínio religioso de uma cidade contra outros deuses.

## Conceitos implementados

- **Mapa principal** com visão holística da cidade (estilo painel estratégico).
- **Domínio por distrito**: cada bairro tem influência religiosa de todos os deuses.
- **Comunicação imperfeita**: inspirações/visões/vozes têm ambiguidade.
- **Pedidos dos seguidores** atualizados a cada turno.
- **Esferas divinas** com perfis de seguidores diferentes.
- **Grimório amplo**: 30 rituais por esfera (gerados de combinações de foco+finalidade).
- **Loop sandbox**: intervenção divina + avanço do mundo simulado + ação de rivais.
- **Condição de vitória opcional**: seu culto dominar todos os bairros.

## Rodando

```bash
cd projetos/deus_da_cidade
python3 app.py
```

Abra: `http://localhost:5000`

## Dependência

- Flask

```bash
pip install flask
```
