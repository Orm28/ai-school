from agents_demo import stock
tools={"stock":stock}
name="delete_all"
print("blocked" if name not in tools else tools[name]("moon"))
