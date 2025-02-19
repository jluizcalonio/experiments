#Create a Python code for a random story generator

import random

# list of possible story beginnings
beginnings = ["Once upon a time", "In a land far, far away", "Long ago, in a galaxy far, far away"]

# list of possible story endings
endings = ["The End", "The End.", "The End!"]

# list of possible story genres
genres = ["fairy tale", "sci-fi", "comedy", "drama", "horror", "mystery"]

# list of possible story protagonists
protagonists = ["a brave knight", "a beautiful princess", "a daring adventurer", "a clever sorcerer"]

# list of possible story villains
villains = ["a wicked witch", "a cruel king", "a terrible monster", "a powerful sorcerer"]

# list of possible story settings
settings = ["a dark forest", "a haunted castle", "a faraway kingdom", "a magical kingdom"]

# list of possible story objects
objects = ["a magical sword", "a beautiful necklace", "a golden crown", "a magical potion"]

# list of possible story conflicts
conflicts = ["must save the kingdom from", "must defeat", "must find", "must rescue"]

# randomly select a story beginning, ending, genre, protagonist, villain, setting, object, and conflict
beginning = random.choice(beginnings)
ending = random.choice(endings)
genre = random.choice(genres)
protagonist = random.choice(protagonists)
villain = random.choice(villains)
setting = random.choice(settings)
object = random.choice(objects)
conflict = random.choice(conflicts)

# print the story
print(beginning)
print("There once was " + protagonist + " who " + conflict + " " + villain)
print("This took place in " + setting + " and the " + protagonist + " had to find " + object)
print(ending)

#Create a Python code for a sci-fi story generator

import random

# list of possible story plots
story_plots = [
"A group of friends discover a secret government experiment",
"A young woman discovers her true identity",
"A group of friends go on a quest to find a lost city",
"A group of friends discover a secret society",
"A group of friends uncover a conspiracy",
"A group of friends are caught in a time loop",
"A group of friends are stranded on a deserted island"
]

# list of possible locations
locations = [
"a secret government laboratory",
"a remote island",
"a lost city",
"a secret society",
"a remote mountain",
"a deserted beach",
"a dense forest"
]

# list of possible characters
characters = [
"a scientist",
"a government agent",
"a explorer",
"a journalist",
"a photographer",
"a teacher",
"a student"
]

# generates a random plot from the list of story plots
story_plot = random.choice(story_plots)

# generates a random location from the list of locations
location = random.choice(locations)

# generates a random character from the list of characters
character = random.choice(characters)

# prints the story plot, location and character
print("The story is about " + story_plot + " who are stranded on " + location + " with " + character)