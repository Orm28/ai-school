from team import supervisor
assert supervisor("hours")["source"]=="hours"
assert supervisor("books")["source"]=="books"
assert supervisor("coffee")["source"] is None
print("passed")
