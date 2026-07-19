from .library import Library
import json

class LibManager:
    def __init__(self, libraries: list[Library] | None = None):
        self.libraries = libraries

    def __str__(self) -> str:
        return_string: str = "\n\n+------ Start of this set of libraries ------+\n\n"
        if self.libraries:
            for library in self.libraries:
                return_string = return_string + (
                    f"{str(library)}\n"
                )
            return return_string + (
                "+------ End of this set of libraries ------+\n\n"
            )
        return f"\n| ====== Empty Library Manager ====== |\n"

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

    def save_to_json(self, file_name: str) -> None:
        with open(file_name, "w") as file:
            json.dump(self.to_dict(), file)

    def load_from_json(self, file_name: str) -> LibManager:
        with open(file_name, "r") as file:
            return LibManager.from_dict(json.load(file))
