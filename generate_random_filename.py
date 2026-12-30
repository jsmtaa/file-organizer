from pathlib import Path
from random import randint

test_path = Path("test")

children = []

def generate_random_letter():
    return chr(ord('a') + randint(0, 25))

for child in test_path.iterdir():

    word = ''
    for i in range(randint(4, 8)):
        word += generate_random_letter()

    ext = str(child).split('.')[-1]
    Path(child).rename(f"{test_path}/{word}.{ext}")
