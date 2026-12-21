# Typed Dict is a way to define a dictionary with specific key-value types in Python. 
# Its basically typehinting for dictionaries. It allows you to specify the expected 
# types for the keys and values in a dictionary
# doesnt validate data at runtime, but it helps with static type checking and code readability.

from typing import TypedDict
class Person(TypedDict):
    name: str
    age: int
    email: str
# even if we change type of age to string, it will not throw any error at runtime, but it will be flagged by static type checkers like mypy.
new_person = Person(name="John Doe", age='30', email="john.doe@example.com")
print(new_person)  