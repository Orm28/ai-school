from dataclasses import dataclass

BOOKS={"moon":2,"sun":0}
@dataclass
class ToolResult:
    ok:bool
    value:str

def lookup_book(book:str)->str:
    """Return stock count for a supported book; read only."""
    if not isinstance(book,str) or len(book)>40:return "invalid input"
    key=book.strip().lower()
    return str(BOOKS[key]) if key in BOOKS else "unknown"

def hours()->str:
    """Return opening hours; read only."""
    return "09:00-18:00"

def call_tool(name,args):
    if not isinstance(args,dict):return ToolResult(False,"invalid arguments")
    if name=="lookup_book" and set(args)=={"book"} and isinstance(args["book"],str) and 1<=len(args["book"].strip())<=40:
        return ToolResult(True,lookup_book(args["book"]))
    if name=="hours" and not args:return ToolResult(True,hours())
    return ToolResult(False,"tool or arguments denied")
