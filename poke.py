import requests

nome = input("Qual o pokemon?").strip().lower()
quantidadePokemons = input("Quantos pokemons você deseja ver").strip().lower()
dadosPokemonURL = "https://pokeapi.co/api/v2/pokemon/"+nome
pokemonsDiponiveisURL = "https://pokeapi.co/api/v2/pokemon?limit="+quantidadePokemons

resposta = requests.get(pokemonsDiponiveisURL)
print("Status: ", resposta.status_code)

dados = resposta.json()

print("--- Informações gerais ---")
print("Nome: ", dados["name"])
print("Número: ", dados["id"])
print("Altura: ", dados["height"])
print("Peso: ", dados["weight"])

print("--- Tipo ---")
for item in dados["types"]:
    print("-", item["type"]["name"])

print("--- Stats ---")
for stat in dados["stats"]:
    print("-", stat["stat"]["name"], ":", stat["base_stat"])

