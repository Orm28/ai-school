from pydantic import BaseModel, Field, ValidationError
class Ask(BaseModel): question: str=Field(min_length=2)
print(Ask(question="AI").model_dump())
try: Ask(question="")
except ValidationError: print("invalid")
