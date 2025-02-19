stuff = []

while True:
    user = input(': ')
    if user == 'a':
        stuff.append('ab')
    elif user == 'b':
        stuff.append('a')
    elif user == 'stop':
        break
    else:
        stuff.append('NADAAAA')

for thing in stuff:
    print(thing)