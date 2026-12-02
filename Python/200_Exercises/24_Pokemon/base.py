import requests

pokemon_name = (input("Ënter the name of the Pokemon you want to learn about: ").strip().lower())

pokemon = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}").json()

print(pokemon["id"])
print(pokemon["types"][0]["type"]["name"])
print(pokemon["base_experience"])
print(pokemon["abilities"][0]["ability"]["name"])
print(pokemon["stats"][0]["base_stat"])