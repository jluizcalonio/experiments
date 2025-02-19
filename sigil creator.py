vowel = ['A', 'E', 'I', 'O', 'U']

desire = input('State your desire: ').upper().strip()
sigil_vowels = []
sigil_consonants = []
sigil = []

for letter in desire:
    if letter not in sigil_vowels and letter not in sigil_consonants:
        if letter in vowel:
            sigil_vowels.append(letter)
        else:
            sigil_consonants.append(letter)
if ' ' in sigil_consonants:
    sigil_consonants.remove(' ')

print(sigil_vowels)
print(sigil_consonants)

if len(sigil_consonants) > len(sigil_vowels):
    longest_string = sigil_consonants
    shortest_string = sigil_vowels
else:
    longest_string = sigil_vowels
    shortest_string = sigil_consonants

print(longest_string)
print(shortest_string)

try:
    for n in len(longest_string) - 1:
        sigil.append(longest_string[n] + sigil_vowels[n])
except:
    for n in len(shortest_string) - len(longest_string):
        sigil.append(longest_string[n] + sigil_vowels[n])

print(sigil)
# for n in len(sigil_vowels):
    # sigil_vowels[n]