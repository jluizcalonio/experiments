import cyam

character_choices = ['Druid', 'Darkblade', 'Warrior']
character = int(input('Choose your character.\n'
                      '[1] Druid\n'
                      '[2] Darkblade\n'
                      '[3] Warrior\n'
                      '> '))
character = character_choices[character - 1]

print(f'You are a {character}.')

if character == 'Druid':
    mana = 2
    dexterity = 1
    strength = 1
elif character == 'Darkblade':
    mana = 1
    dexterity = 2
    strength = 1
elif character == 'Warrior':
    mana = 1
    dexterity = 1
    strength = 2

print(f'Your attributes:\n'
      f'Mana: {mana}\n'
      f'Dexterity: {dexterity}\n'
      f'Strength: {strength}')

cyam.divider('Start of the scene.')
scn1 = int(input(f'You are at the crossroad. You sense a powerful force with this place, but you cannot grasp exactly'
             f' what it is.\n'
             f'What do you want to do?\n'
             f'[1] Go north \n[2] Go South \n[3] Go East \n[4] Go West\n'
             f'> '))

# CONDITIONS
cyam.scn1_conditions(scn1)

