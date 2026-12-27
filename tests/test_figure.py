import warnings

import matplotlib.pyplot as plt
import pytest

import pysketcher as ps
from pysketcher.backend.backend import Backend
from pysketcher.backend.matplotlib import MatplotlibBackend


def test_figure_close_releases_matplotlib_figure():
    before = len(plt.get_fignums())
    fig = ps.Figure(0, 3, 0, 3, backend=MatplotlibBackend)
    assert len(plt.get_fignums()) == before + 1
    fig.close()
    assert len(plt.get_fignums()) == before
    fig.close()
    assert len(plt.get_fignums()) == before


def test_figure_context_manager_prevents_open_figure_warning():
    before = len(plt.get_fignums())
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", RuntimeWarning)
        for _ in range(25):
            with ps.Figure(0, 3, 0, 3, backend=MatplotlibBackend) as fig:
                fig.add(ps.Circle(ps.Point(1.5, 1.5), 1))
    runtime_warnings = [w for w in caught if issubclass(w.category, RuntimeWarning)]
    assert runtime_warnings == []
    assert len(plt.get_fignums()) == before


def test_figure_context_manager_closes_on_exception():
    before = len(plt.get_fignums())
    with pytest.raises(RuntimeError, match="boom"):
        with ps.Figure(0, 3, 0, 3, backend=MatplotlibBackend):
            raise RuntimeError("boom")
    assert len(plt.get_fignums()) == before


def test_custom_backend_without_close_override():
    class DummyBackend(Backend):
        def __init__(self, x_min, x_max, y_min, y_max):
            pass

        def add(self, shape: object) -> None:
            pass

        def erase(self) -> None:
            pass

        def show(self) -> None:
            pass

        def save(self, filename: str) -> None:
            pass

    with ps.Figure(0, 3, 0, 3, backend=DummyBackend) as fig:
        fig.close()
