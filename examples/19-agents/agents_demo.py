def stock(book: str)->str:
    data={"moon":"available","sun":"unavailable"}
    return data.get(book.lower(),"unknown")
def run_mock(question):
    state={"question":question,"steps":[]}
    for _ in range(3):
        if not state["steps"]:
            state["steps"].append({"tool":"stock","result":stock("moon")})
        else:
            return {"answer":state["steps"][-1]["result"],"state":state}
    return {"answer":"stopped","state":state}
