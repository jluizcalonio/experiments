import sys
while True:
    while True:
        print('Enter the Nth Fibonacci number you wish to calculate')
        print('Or type "Q" to quit: ')
        resp = input('> ').strip().upper()

        if resp == 'Q':
            print('Thx for playing!')
            sys.exit()
        if resp.isdecimal() and int(resp) != 0:
            nth = int(resp)
            break
        print('Please, enter a number greater than 0 or "Q".')
    print()

    # Handle the special cases if user input numbers 1 or 2
    if nth == 1:
        print('0')
        print()
        print('The #1 Fibonacci number is 0.')
        continue
    elif nth == 2:
        print('0, 1')
        print()
        print('The #2 Fibonacci number is 1.')
        continue

    # Display warning if the user entered a large number
    if nth > 10000:
        print('WARNING: This will take a while to display'
              'on the screen. If you want to quit this program'
              'before it is done, press Ctrl-C.'
              'Press Enter to begin...')

    # Calculate the nth Fibonacci number
    secondToLastNumber = 0
    lastNumber = 1
    fibNumbersCalculated = 2
    print('0, 1, ', end='') # Display the first 2 Fibonacci numbers

    while True:
        nextNumber = secondToLastNumber + lastNumber
        fibNumbersCalculated += 1

        print(nextNumber, end='')

        if fibNumbersCalculated == nth:
            print()
            print(f'The {fibNumbersCalculated}# Fibonacci number is {nextNumber}', sep='')
            break

        print(', ', end='')

        secondToLastNumber = lastNumber
        lastNumber = nextNumber
