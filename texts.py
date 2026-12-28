import os
import random

# I find the folder of this file
folder = os.path.dirname(os.path.abspath(__file__))


# I read all line from file and put them in a list
def read_texts(file_name):
    path = os.path.join(folder, "data", file_name)
    result = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            # i skip empty lines
            if line:
                result.append(line)
    return result


# I choose one random text from the list
def pick_text(items):
    idx = random.randrange(len(items))
    return items[idx]
