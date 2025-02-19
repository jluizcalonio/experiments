import random
from time import sleep

traits = [
    'An agile', 'A beautiful', 'A big', 'A cruel', 'An energetic', 'An exotic', 'A ferocious',
    'A fierce', 'A graceful', 'A hideous', 'An intimidating', 'A majestic',
    'A regal', 'A serious', 'An ugly', 'A vibrant', 'A disgusting',
]
mood = [
    'happy', 'passionate', 'crazy', 'angry', 'sad', 'depressed', 'elated', 'excited', 'anxious',
    'scared', 'uneasy', 'disgusted', 'fearful', 'confused', 'skeptical', 'glad', 'careful',
    'annoying', 'playful', 'desperate', 'mischievous', 'curious',
]
color = [
    'yellow', 'green', 'orange', 'pink', 'red', 'magenta', 'cyan', 'crimson', 'gray', 'black',
    'brown', 'white', 'purple', 'violet', 'lilac', 'olive', 'turquoise', 'ochre', 'golden', 'blue',
    'dark blue', 'dark gray', 'dark red', 'silvery', 'scarlet',
]
animal = [
    'monkey', 'dog', 'giraffe', 'cat', 'bear', 'penguin', 'bat', 'kangaroo', 'guinea pig', 'crocodile',
    'chicken', 'llama', 'butterfly', 'ox', 'goat', 'horse', 'camel', 'parrot', 'mouse', 'squirrel', 'fox',
    'cheetah', 'jaguar', 'anteater', 'flamingo', 'lemur', 'alpaca', 'panda', 'gorilla', 'otter', 'hyena',
    'jackal', 'zebra', 'sloth', 'koala', 'warthog', 'leopard', 'ocelot', 'cassowary', 'hare', 'ibex', 'lynx',
    'hedgehog', 'honey badger', 'elk', 'reindeer', 'civet', 'pig', 'condor', 'wolf', 'lizard', 'iguana', 'mongoose',
    'duck', 'frog'
]
action = [
    'killing', 'hugging', 'licking', 'kicking', 'fucking', 'calling', 'rescuing', 'attacking', 'eating',
    'following', 'chasing', 'attracting', 'robbing', 'watching', 'observing', 'hunting', 'raping', 'helping',
    'summoning', 'reprimanding', 'humiliating', 'butchering', 'dragging', 'torturing', 'interrogating', 'pushing',
    'carrying', 'pulling',
]
target = [
    'a man', 'a woman', 'itself', 'another of its kind', 'a tree', 'a boy', 'a girl', 'a stranger', 'a soldier',
    'the Devil', 'Hitler', 'a nun', 'a nun', 'a priest', 'a samurai', 'a vampire', 'a zombie', 'a ghost', 'a demon',
    'its offspring',
]

def rnd_prompt():
    z = random.choice(traits)
    a = random.choice(mood)
    b = random.choice(color)
    c = random.choice(animal)
    d = random.choice(action)
    e = random.choice(target)
    prompt1 = z, a, b, c, d, e
    prompt2 = z, a, b, c, d, e
    prompt3 = z, a, b, c, d, e
    prompt4 = z, a, b, c, d, e
    prompt5 = z, a, b, c, d, e
    promptslist = [prompt1, prompt2, prompt3, prompt4, prompt5]
    prompts = random.choice(promptslist)
    return prompts

print('PROMPT GENERATOR')
print('Wait 1 second before each prompt')

def Prompt():
    while True:
        action = input("Press Enter to generate prompts or press 'q' to quit:\n")
        if action.lower() == 'q':
            exit()
        else:
            break

# while True:
#     sleep(0.5)
#     rnd_prompt()
#     print(f"{' '.join(rnd_prompt())}.")
#     Prompt()
#     sleep(0.5)



# Sorting lists alphabetically

def sort_alphabetic(lista):
    lista = sorted(lista)
    return lista

# Retirando "A" e "An" da lista traits
c = 0
for trait in traits:
    if 'A' in trait:
        trait = trait.replace('A ', '')
    if 'An' in trait:
        trait = trait.replace('An ', '')
    traits[c] = trait
    c += 1

lists = [traits, mood, color, animal, action, target]

c = 0
for lista_um in lists:
    lists[c] = sort_alphabetic(lista_um)
    c += 1

# Colocando de volta "A" e "An" na lista traits
vowels = 'a', 'e', 'i', 'o', 'u'
c = 0
for trait in traits:
    if trait[0] in vowels:
        trait = 'An ' + trait
    else:
        trait = 'A ' + trait
    traits[c] = trait
    c += 1
lists[0] = traits

# Printando as listas já em ordem alfabética
for lista_um in lists:
    print(lista_um)

# Checando nomes repetidos nas listas
nao_repetidos = []
repetidos = []
for lista_um in lists:
    for element in lista_um:
        if element in nao_repetidos:
            repetidos.append(element)
        else:
            nao_repetidos.append(element)
print(f'Repetidos: {repetidos}')
