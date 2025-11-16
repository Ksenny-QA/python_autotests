import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = '5072e60027504a0b5f6354fc08da52a5'
HEADER = {'Content-Type': 'application/json', 'trainer_token': TOKEN}
LEVEL = '5'
TRAINER_ID = '42700'

def test_status_code():
    response = requests.get(url=f'{URL}/trainers', params={'level': LEVEL, 'trainer_id': TRAINER_ID})
    assert response.status_code == 200