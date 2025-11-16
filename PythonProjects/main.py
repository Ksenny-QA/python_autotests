import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = '5072e60027504a0b5f6354fc08da52a5'
HEADER = {'Content-Type': 'application/json', 'trainer_token': TOKEN}

body_registration = {
    "trainer_token" : TOKEN,
    "email" : "ksenny1708@yandex.ru",
    "password" : "Zxqy-777"
}

body_confirmation = {
    "trainer_token" : TOKEN
}


body_create_pokemon = {
    "name": "Пикачу",
    "photo_id": 25
}


response_create = requests.post(url=f'{URL}/pokemons', headers = HEADER, json = body_create_pokemon)
print(response_create.text)

message = response_create.json()['message']
print(message)