# The Boredless Tourist

# Task 1-3: we use git to create our first commit

# Task 4: this is our list of destinations 
destinations = ["Paris, France", "Shanghai, China", "Los Angeles, USA", "São Paulo, Brazil", "Cairo, Egypt"]

# Task 5: defining a test traveler to check our functionality
test_traveler = ['Erin Wilkes', 'Shanghai, China', ['historical site', 'art']]

# Task 6 & 7: saved our file, added it to the git index and performed another commit 

# Task 8-10: this function finds the index of a destination
def get_destination_index(destination):
  destination_index = destinations.index(destination)
  return destination_index

# Task 11-14: testing out our function
print(get_destination_index("Los Angeles, USA"))
print(get_destination_index("Paris, France"))
#print(get_destination_index("Hyderabad, India"))

# Task 15-18: this function returns the index of the traveler's destination
def get_traveler_location(traveler):
  traveler_destination = traveler[1]
  traveler_destination_index = get_destination_index(traveler_destination)
  return traveler_destination_index

# Task 19 & 20: Testing out our function
test_destination_index = get_traveler_location(test_traveler)
print(test_destination_index)

# Task 21-23: saved our file and performed another commit

# Task 24-26: creating an empty list of attractions and printing out how it should look like
attractions = [[] for destination in destinations]
print(attractions)

# Task 27-32: this function adds a new attraction to our attractions list at the appropiate location list
def add_attraction(destination, attraction):
  destination_index = get_destination_index(destination)
  attractions_for_destination = attractions[destination_index]
  attractions_for_destination.append(attraction)

# Task 33 & 34: adding a new attraction to the Los Angeles, USA destination and printing out attractions
add_attraction("Los Angeles, USA", ['Venice Beach', ['beach']])
print(attractions)

# Task 35: adding more attractions
add_attraction("Paris, France", ["the Louvre", ["art", "museum"]])
add_attraction("Paris, France", ["Arc de Triomphe", ["historical site", "monument"]])
add_attraction("Shanghai, China", ["Yu Garden", ["garden", "historical site"]])
add_attraction("Shanghai, China", ["Yuz Museum", ["art", "museum"]])
add_attraction("Shanghai, China", ["Oriental Pearl Tower", ["skyscraper", "viewing deck"]])
add_attraction("Los Angeles, USA", ["LACMA", ["art", "museum"]])
add_attraction("São Paulo, Brazil", ["São Paulo Zoo", ["zoo"]])
add_attraction("São Paulo, Brazil", ["Pátio do Colégio", ["historical site"]])
add_attraction("Cairo, Egypt", ["Pyramids of Giza", ["monument", "historical site"]])
add_attraction("Cairo, Egypt", ["Egyptian Museum", ["museum"]])

# Task 36 & 37: added our changes to our git repo then performed another commit

# Task 38-46: this function find the best places to go based on our destination and our interests
def find_attractions(destination, interests):
  destination_index = get_destination_index(destination)
  attractions_in_city = attractions[destination_index]
  attractions_with_interest = []
  for possible_attraction in attractions_in_city:
    attraction_tags = possible_attraction[1]
    for interest in interests: 
      if interest in attraction_tags:
        attractions_with_interest.append(possible_attraction[0]) # Task 49: changing this line to only append the name of the attraction
  return attractions_with_interest

# Task 47-48 & 50: testing our function
la_arts = find_attractions("Los Angeles, USA", ["art"])
print(la_arts)

# Task 51-52: commited our changes

# Task 53-60: this functions conncects people with the attractions that they are interested in by giving it a list that includes the traveler's name, destination and interests as an argument 
def get_attractions_for_traveler(traveler):
  traveler_destination = traveler[1]
  traveler_interests = traveler[2]
  traveler_attractions = find_attractions(traveler_destination, traveler_interests)
  interests_string = f"Hi {traveler[0]}, we think you'll like these places around {traveler_destination}: "
  for attraction in traveler_attractions:
    interests_string += "the " + attraction
  return interests_string

# Task 61 & 62: testing our function
smills_france = get_attractions_for_traveler(['Dereck Smill', 'Paris, France', ['monument']])
print(smills_france)

# Task 63 & 64: commiting our final update