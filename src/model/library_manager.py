from model import Library

class LibManager:
    def __init__(self, libraries: list[Library] | None = None):
        self.libraries = libraries

    def to_dict(self) -> dict[str, list | None]:
        return_dict = {}
        if self.libraries:
            return_dict["libraries"] = [library.to_dict() for library in self.libraries]
        return return_dict

    @classmethod
    def from_dict(cls, data: dict) -> LibManager:
        if data["libraries"]:
            nest_libraries: list[Library] = [Library.from_dict(lib_data) for lib_data in data["libraries"]]
            return cls(nest_libraries)
        return cls()
