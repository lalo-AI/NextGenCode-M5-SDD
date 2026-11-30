import importlib.util
import os

import pytest


TARGET = os.environ.get("M5_TARGET")

if not TARGET:
    raise RuntimeError(
        "M5_TARGET must point to the discount_engine.py implementation being evaluated"
    )


@pytest.fixture
def calculate_total():
    spec = importlib.util.spec_from_file_location("discount_engine_target", TARGET)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.calculate_total
