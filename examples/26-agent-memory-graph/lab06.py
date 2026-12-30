import tempfile
from pathlib import Path
from memory import Memory
with tempfile.TemporaryDirectory() as root:
    path=str(Path(root)/"history.sqlite")
    m=Memory(path);m.add("a","t","user","hello");m.close()
    m=Memory(path);print(m.recent("a","t"));m.close()
