from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True)
class _Crumb:
    direction: str
    value: Any
    other: Optional[dict[str, Any]]


class Zipper:
    def __init__(
        self,
        value: Any,
        left: Optional[dict[str, Any]] = None,
        right: Optional[dict[str, Any]] = None,
        crumbs: tuple[_Crumb, ...] = (),
    ) -> None:
        self._value = value
        self._left = left
        self._right = right
        self._crumbs = crumbs

    @staticmethod
    def from_tree(tree: Optional[dict[str, Any]]) -> Optional[Zipper]:
        if tree is None:
            return None
        return Zipper(
            value=tree["value"],
            left=tree["left"],
            right=tree["right"],
            crumbs=(),
        )

    def value(self) -> Any:
        return self._value

    def set_value(self, value: Any) -> Zipper:
        return Zipper(
            value=value,
            left=self._left,
            right=self._right,
            crumbs=self._crumbs,
        )

    def left(self) -> Optional[Zipper]:
        if self._left is None:
            return None
        crumb = _Crumb("left", self._value, self._right)
        return Zipper(
            value=self._left["value"],
            left=self._left["left"],
            right=self._left["right"],
            crumbs=self._crumbs + (crumb,),
        )

    def set_left(self, left: Optional[dict[str, Any]]) -> Zipper:
        return Zipper(
            value=self._value,
            left=left,
            right=self._right,
            crumbs=self._crumbs,
        )

    def right(self) -> Optional[Zipper]:
        if self._right is None:
            return None
        crumb = _Crumb("right", self._value, self._left)
        return Zipper(
            value=self._right["value"],
            left=self._right["left"],
            right=self._right["right"],
            crumbs=self._crumbs + (crumb,),
        )

    def set_right(self, right: Optional[dict[str, Any]]) -> Zipper:
        return Zipper(
            value=self._value,
            left=self._left,
            right=right,
            crumbs=self._crumbs,
        )

    def up(self) -> Optional[Zipper]:
        if not self._crumbs:
            return None
        crumb = self._crumbs[-1]
        current_node = {
            "value": self._value,
            "left": self._left,
            "right": self._right,
        }
        if crumb.direction == "left":
            return Zipper(
                value=crumb.value,
                left=current_node,
                right=crumb.other,
                crumbs=self._crumbs[:-1],
            )
        return Zipper(
            value=crumb.value,
            left=crumb.other,
            right=current_node,
            crumbs=self._crumbs[:-1],
        )

    def to_tree(self) -> dict[str, Any]:
        current: Optional[Zipper] = self
        while current is not None and current._crumbs:
            current = current.up()
        assert current is not None
        return {
            "value": current._value,
            "left": current._left,
            "right": current._right,
        }