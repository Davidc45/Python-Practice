def build_person(first_name, last_name, middle_name = '', age = None):
    """Return a dictionary of information about a person"""
    if middle_name:
        person = {'fist': first_name, 'middle': middle_name, 'last' : last_name} 
    else:
        person = {'first' : first_name, 'last': last_name}
    return person

musician = build_person('jimi', 'hendrix')
artist = build_person('first', 'middle', 'last')
print(musician)
print(artist)