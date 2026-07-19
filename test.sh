#!/bin/zsh

uv run -m unittest discover -sv test/test_models
uv run -m unittest discover -sv test/test_model_views
