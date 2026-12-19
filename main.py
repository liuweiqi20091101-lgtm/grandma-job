import os
line = "Grandma, I'm a cloud engineer: I fix other people's computers, except the computers live in a warehouse and nobody knows which one is broken."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
