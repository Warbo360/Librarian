from .library import Library
import json

class LibManager:
    def __init__(self):
        self.libraries: dict[str, Library] = {}

    def add_library(self, library: Library) -> None:
        self.libraries[library.name] = library

    def add_libraries(self, libraries: list[Library]) -> None:
        for library in libraries:
            self.libraries[library.name] = library

    def remove_library(self, lib_name: str) -> Library | None:
        return self.libraries.pop(lib_name) if self.libraries[lib_name] else None

    def remove_all_libraries(self) -> list[Library] | None:
        remove_libraries: list[Library] = []
        if self.libraries:
            for library in self.libraries:
                remove_libraries.append(self.libraries.pop(library))
            return remove_libraries
        return None

    def get_library(self, lib_name: str) -> Library | None:
        return self.libraries[lib_name] if self.libraries[lib_name] else None

    def get_all_libraries(self) -> list[Library]:
        return list(self.libraries.values())

    def to_dict(self) -> dict:
        return {
            "libraries": {
                library_name: library.to_dict() for library_name, library in
                self.libraries.items()
            }
        }

    @classmethod
    def from_dict(cls, data: dict) -> LibManager:
        lib_man: LibManager = LibManager()
        libraries_data: dict = data.get("libraries", {})
        for _, library_dict in libraries_data.items():
            library = Library.from_dict(library_dict)
            lib_man.add_library(library)
        return lib_man

    def __str__(self) -> str:
        return_string: str = "\n\n+------ Start of this set of libraries ------+\n"
        if self.libraries:
            for library in self.libraries:
                return_string = return_string + (
                    f"{str(library)}"
                )
            return return_string + (
                "\n+------ End of this set of libraries ------+\n\n"
            )
        return f"\n\n| ====== Empty Library Manager ====== |\n\n"

    def save_to_json(self, file_name: str) -> None:
        with open(file_name, "w") as file:
            json.dump(self.to_dict(), file)

    def load_from_json(self, file_name: str) -> LibManager:
        with open(file_name, "r") as file:
            return LibManager.from_dict(json.load(file))
