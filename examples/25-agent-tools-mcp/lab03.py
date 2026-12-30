import json
from tools_demo import call_tool
x=json.loads('{"name":"lookup_book","args":{"book":"moon"}}')
print(call_tool(x["name"],x["args"]))
