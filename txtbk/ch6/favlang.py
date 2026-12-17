favorite_languages = {
 'jen': 'python',
 'sarah': 'c',
 'edward': 'rust',
 'phil': 'python',
 'david': 'c++'
 }

language = favorite_languages['sarah'].title()

print(f"Sarah's favorite language is {language}.")

for name, lang in favorite_languages.items():
    print(f"{name.title()}'s favorite language is: {lang}!")

for name in favorite_languages.keys():
    print(f"Special thanks to {name.title()} for participating in this poll. ")

if 'erin' not in favorite_languages.keys():
    print("Erin, please take our poll!")

if 'c++' not in favorite_languages.values():
    print("wow is there really no actual developers here?")

c_dev = next(name for name, lang in favorite_languages.items() if lang == 'c++')
if 'c++' in favorite_languages.values():
    print(f"Oh wait no just kidding there is a real developer and it's {c_dev}")

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you for taking the poll. ")

for lang in favorite_languages.values():
    print(f"{lang} was a hot contender for developers i see")