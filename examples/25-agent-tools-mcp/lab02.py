import inspect
from tools_demo import lookup_book
print(inspect.signature(lookup_book),lookup_book.__doc__)
