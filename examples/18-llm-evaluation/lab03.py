import json
for s in ['{"label":"ok"}','{"label":2}']:
    x=json.loads(s)
    print(isinstance(x.get("label"),str))
