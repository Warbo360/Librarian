from copyreg import remove_extension
from .library import Library
import json

class LibManager:
    def __init__(self, libraries: list[Library] | None = None):
        self.libraries: dict[str, Library] = {library.lib_id: library for library in libraries} if libraries else {}

    def add_library(self, library: Library) -> None:
        self.libraries[library.lib_id] = library

    def add_libraries(self, libraries: list[Library]) -> None:
        for library in libraries:
            self.libraries[library.lib_id] = library

    def remove_library(self, lib: Library) -> Library | None:
        return self.libraries.pop(lib.lib_id) if self.libraries[lib.lib_id] else None

    def remove_libraries(self, libs: list[Library]) -> list[Library]:
        book_list: list[Library] = []
        for lib in libs:
            if lib.lib_id in self.libraries:
                popped_lib: Library | None = self.remove_library(lib)
                if popped_lib:
                    book_list.append(popped_lib)
        return book_list

    def remove_all_libraries(self) -> list[Library]:
        rm_libraries: list[Library] = list(self.libraries.values()) if self.libraries else []
        self.libraries.clear()
        return rm_libraries

    def get_library(self, lib: Library) -> Library | None:
        return self.libraries[lib.lib_id] if self.libraries[lib.lib_id] else None

    def get_libraries(self, libs: list[Library]) -> list[Library]:
        ls_list: list[Library] = []
        for lib in libs:
            current_lib = self.get_library(lib)
            if current_lib:
                ls_list.append(current_lib)
        return ls_list

    def get_all_libraries(self) -> list[Library]:
        return list(self.libraries.values()) if self.libraries else []

    def to_dict(self) -> dict:
        return {"libraries": {library_id: library.to_dict() for library_id, library in self.libraries.items()}}

    @classmethod
    def from_dict(cls, data: dict) -> LibManager:
        lib_man: LibManager = LibManager()
        libraries_data: dict = data.get("libraries", {})
        for _, library_dict in libraries_data.items():
            library = Library.from_dict(library_dict)
            lib_man.add_library(library)
        return lib_man

    def __str__(self) -> str:
        libraries_str: str = "\n".join(f"{str(library)}" for library in self.libraries.values()) if self.libraries else (
        f"\n+************************************* No Libraries ************************************************+"
        )
        return (
            f"\n+====================================== Libraries ==================================================+\n"
            f"{libraries_str}\n"
            f"\n+===================================================================================================+\n"
        )

    def __repr__(self) -> str:
        libraries_str: list = list(self.libraries.values())
        return f"LibManager({libraries_str!r})"

    def save_to_json(self, file_name: str) -> None:
        with open(file_name, "w") as file:
            json.dump(self.to_dict(), file)

    def load_from_json(self, file_name: str) -> LibManager:
        with open(file_name, "r") as file:
            return LibManager.from_dict(json.load(file))
