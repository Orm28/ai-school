from router import choose
assert choose("classify", local_only=True)=="local"
print(choose("classify", True))