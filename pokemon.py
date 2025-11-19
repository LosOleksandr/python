import os

from dotenv import load_dotenv


class PokemonService:
    def __init__(self) -> None:
        load_dotenv()
        self.BASE_URL = os.environ["BASE_URL"]

    def log(self):
        print(self.BASE_URL)


service = PokemonService()

service.log()
