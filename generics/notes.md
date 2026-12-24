### Generics:

- `Any` will allow you to pass any data type while Generics will let you to pass only that data type which you have defined in TypeVar object.
- we can define more than 1 type in TypeVar, if we pass int & float then it will allow you to pass either int type or float type parameters.
T = TypeVar("T", int, float)
