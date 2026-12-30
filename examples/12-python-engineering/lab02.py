from dataclasses import dataclass
@dataclass
class Doc:
    id: str
    text: str
print(Doc("a","hello"))
