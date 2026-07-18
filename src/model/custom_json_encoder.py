from .book import Book
from .library import Library
import json

# Custom encoder, just extends functionality to dump as json for the Library
# and book object

class CustomEncoder(json.JSONEncoder):
    def default(self, obj: object) -> object:
        if isinstance(obj, (Library, Book)):
            data = obj.__dict__.copy()
            data["__type__"] = obj.__class__.__name__
            return data
        return super().default(obj)

def custom_decoder(dct):
    if "__type__" in dct:
        type_name: str = dct.pop("__type__")
        if type_name == "Book":
            return Book(**dct)
        elif type_name == "Library":
            return Library(**dct)
    return dct
