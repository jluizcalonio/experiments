# CYAM = Choose Your Adventure Modules

def divider(msg):
    print('*' * 30)
    print(msg)
    print('*' * 30)

# SCENE 1 CONDITIONS
def scn1_conditions(n):
    if n == 1:
        print('You go North.')
    elif n == 2:
        print('You go South.')
    elif n == 3:
        print('You go East.')
    elif n == 4:
        print('You go West.')

