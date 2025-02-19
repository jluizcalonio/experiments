import random

print('Choose a dialogue line.')
# Player lines - Questions 1:
line1_1 = 'Give me your cell phone or you will die!'
line1_2 = 'Welcome to this beautiful world, human.'
line1_3 = "I couldn't care less about you, why are you looking at me?"

# Responses
# To line1
resp1_possibilities = ["No no no no! Please! Don't hurt me! Here it is! Take it but spare my life!",
                       "C'mon, you're not being serious are you? ARE YOU??",
                       "Fuck you!! I'll kill you before you try to take it from me! It's my life!!",
                       "HELP! HEEELP!! He's threatening me!"]
r1_random = random.randint(0, 3)
resp1 = resp1_possibilities[r1_random]

# To line2
resp2_possibilities = ["Oh thanks a lot for this warm reception. I've just arrived and it feels good.",
                       "Oh, welcome, too! Are you human, by the way? Well, I hope you're enjoying the ride.",
                       "Yeah, whatever.",
                       "Shut the fuck up, you will not fool me!"]
r2_random = random.randint(0, 3)
resp2 = resp2_possibilities[r2_random]

# To line3
resp3_possibilities = ["Oh, sorry to bother you! It was not my intention, ok? Sorry, sorry.",
                       "Don't let my beauty hypnotize you, you may forget to breathe.",
                       "To admire your ugliness.",
                       "I look wherever I want and nobody's saying otherwise! Get used to it!"]
r3_random = random.randint(0, 3)
resp3 = resp3_possibilities[r3_random]

while True:
    choice1 = input(f'[1] - {line1_1}\n[2] - {line1_2}\n[3] - {line1_3}\n> ')
    if choice1.isnumeric():
        choice1 = int(choice1)
    if choice1 < 4:
        if choice1 == 1:
            print(f'YOU: {line1_1}')
            print(f'PERSON: {resp1}')
            if r1_random > 1:
                break
        elif choice1 == 2:
            print(f'YOU: {line1_2}')
            print(f'PERSON: {resp2}')
            if r2_random > 2:
                break
        else:
            print(f'YOU: {line1_3}')
            print(f'PERSON: {resp3}')
            if r3_random > 2:
                break

    else:
        print('Choose between 1 and 3!')
        choice1 = int(input(f'[1] - {line1_1}\n[2] - {line1_2}\n[3] - {line1_3}\n> '))



