import requests 

def get_pokedata(pokemon):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon}"
    # necesitamos saber si es get, post, put
    response = requests.get(url)

    #respuesta satisfactoria
    if response.status_code==200:
        return response.json()
    else:
        print("No se encontro ese pokemon")
        return None

def get_pokeinfo(data):
    name = data["name"]
    height = data["height"]
    weight = data["weight"]
    types = [t["type"]["name"] for t in data["types"]]


    print("\______ información de {name} ____ ")

    print(f"Altura {height}")
    print(f"Peso {weight}")
    print(f"Typos {', '.join(types)}")


def main():
    print("Bienvenidos a la pokedex en Python")

    pokemon = input("Ingresa el nombre del pokemon o el numero de la pokedex?")

    data = get_pokedata(pokemon)

    if data:
        get_pokeinfo(data)

if __name__ == "__main__":
    main()