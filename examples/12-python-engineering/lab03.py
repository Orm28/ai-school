class Retriever:
    def find(self,q): return ["doc-"+q]
class Service:
    def __init__(self,retriever): self.retriever=retriever
    def ask(self,q): return self.retriever.find(q)
print(Service(Retriever()).ask("AI"))
