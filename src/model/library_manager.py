import os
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

    def remove_library(self, library_id: str) -> Library | None:
        return self.libraries.pop(library_id, None)

    def remove_libraries(self, libs: list[str]) -> list[Library]:
        book_list: list[Library] = []
        for lib in libs:
            popped_lib: Library | None = self.remove_library(lib)
            if popped_lib:
                book_list.append(popped_lib)
        return book_list

    def remove_all_libraries(self) -> list[Library]:
        rm_libraries: list[Library] = list(self.libraries.values()) if self.libraries else []
        self.libraries.clear()
        return rm_libraries

    def get_library(self, library_id: str) -> Library | None:
        return self.libraries.get(library_id)

    def get_libraries(self, libs: list[str]) -> list[Library]:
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
        with open(file_name, "w", encoding = "utf-8") as file:
            json.dump(self.to_dict(), file)

    def load_from_json(self, file_name: str) -> None:
        if not os.path.exists(file_name):
            return
        try:
            with open(file_name, "r", encoding = "utf-8") as file:
                raw_data = json.load(file)
            self.libraries.clear()
            libraries_data: dict = raw_data.get("libraries", {})

            for lib_id, library_dict in libraries_data.items():
                self.libraries[lib_id] = Library.from_dict(library_dict)
        except Exception as e:
            print(f"Failed to restore project storage system: {e}")
