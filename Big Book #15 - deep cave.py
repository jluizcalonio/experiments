"""Deep Cave, by Al Sweigart al@inventwithpython.com
 2. An animation of a deep cave that goes forever into the earth.
 3. View this code at https://nostarch.com/big-book-small-python-projects
 4. Tags: tiny, beginner, scrolling, artistic"""


import randomstuff, sys, time

# Setting up the constants
WIDTH = 70 # (!) Try changing this to 10 or 30
PAUSE_PERIOD = 0.5

print('Deep Cave by Al Sweigart')
print('-=-'*20)
print('Press Ctrl+C to stop.')
time.sleep(1.5)

leftWidth = 20
gapWidth = 10

while True:
    rightWidth = WIDTH - gapWidth - leftWidth # Display the tunnel segment
    print(('#' * leftWidth) + (',' * gapWidth) + ('#' * rightWidth))
    try: # Check for Ctrl+C press during the brief pause
        time.sleep(PAUSE_PERIOD)
    except KeyboardInterrupt:
        sys.exit()
    diceRoll = random.randint(1,6)
    if diceRoll == 1 and leftWidth > 1:
        leftWidth = leftWidth - 1 # Decrease left side width
    else:
        pass # Do nothing; no change in left side width
    if diceRoll == 3: # ADICIONEI ESSE BLOCO AQUI
        leftWidth = leftWidth + 1
    # Adjust the gap width:
    # (!) Try uncommenting all of the following code:
    diceRoll = random.randint(1, 6)
    if diceRoll == 1 and gapWidth > 1:
        gapWidth = gapWidth - 1
    elif diceRoll == 2 and leftWidth + gapWidth < WIDTH - 1:
        gapWidth = gapWidth + 2 # Increase gap width
    else:
        pass