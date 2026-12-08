from __future__ import annotations

from collections.abc import Callable
from typing import Any


class _ReactiveCell:
    """Base reactive cell supporting dependent compute cells."""

    def __init__(self, value: Any) -> None:
        self._value = value
        self._dependents: list[ComputeCell] = []

    @property
    def value(self) -> Any:
        return self._value

    def _register_dependent(self, cell: ComputeCell) -> None:
        if cell not in self._dependents:
            self._dependents.append(cell)


class InputCell(_ReactiveCell):
    """Cell holding a directly settable value."""

    def __init__(self, initial_value: Any) -> None:
        super().__init__(initial_value)

    @property
    def value(self) -> Any:
        return self._value

    @value.setter
    def value(self, new_value: Any) -> None:
        if new_value == self._value:
            return

        # Snapshot stable values before propagation so callbacks only fire when
        # a compute cell's final value differs from its prior stable value.
        compute_cells = self._collect_reachable_compute_cells()
        previous_values = {cell: cell._value for cell in compute_cells}

        self._value = new_value

        for cell in compute_cells:
            cell._recompute()

        for cell in compute_cells:
            if cell._value != previous_values[cell]:
                cell._fire_callbacks()

    def _collect_reachable_compute_cells(self) -> list[ComputeCell]:
        """Return downstream ComputeCells ordered so upstream dependencies update first."""
        visited: set[ComputeCell] = set()
        order: list[ComputeCell] = []

        def dfs(node: _ReactiveCell) -> None:
            for dep in node._dependents:
                if dep not in visited:
                    visited.add(dep)
                    dfs(dep)
                    order.append(dep)

        dfs(self)
        order.reverse()
        return order


class ComputeCell(_ReactiveCell):
    """Cell whose value is computed from upstream cells with change callbacks."""

    def __init__(
        self,
        inputs: list[_ReactiveCell],
        compute_function: Callable[[list[Any]], Any],
    ) -> None:
        self._inputs = list(inputs)
        self._compute_function = compute_function
        self._callbacks: set[Callable[[Any], None]] = set()
        initial_val = self._compute_function([cell.value for cell in self._inputs])
        super().__init__(initial_val)

        for upstream in self._inputs:
            upstream._register_dependent(self)

    def _recompute(self) -> None:
        self._value = self._compute_function([cell.value for cell in self._inputs])

    def _fire_callbacks(self) -> None:
        for callback in list(self._callbacks):
            callback(self._value)

    def add_callback(self, callback: Callable[[Any], None]) -> None:
        """Register a change notification callback."""
        self._callbacks.add(callback)

    def remove_callback(self, callback: Callable[[Any], None]) -> None:
        """Unregister a previously added change notification callback."""
        self._callbacks.discard(callback)