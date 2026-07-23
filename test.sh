#!/bin/zsh

uv run -m unittest discover -sv test/test_model/test_book/
uv run -m unittest discover -sv test/test_model/test_library/
