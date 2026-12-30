def execute(approved):
    return "would execute demo operation" if approved else "needs approval"
print(execute(False))
