from typing import Literal


class Point:
    def __init__(self, parents=None, x=None, y=None, link=None):
        self.__x: int | None = x
        self.__y: int | None = y
        self.__completed = False
        self.__head = bool(x)
        self.__parents: list[Point] = []
        self.__parent_link: tuple[int, int] | Literal["between"] | None = link
        self.__children: list[Point] = []
        if parents is not None:
            for parent in parents:
                self.__parents.append(parent)

    def update_elf(self, parents=None, x=None, y=None, link=None):
        self.__x = x
        self.__y = y
        self.__head = bool(x)
        self.__parent_link = link
        if parents is not None:
            for parent in parents:
                self.__parents.append(parent)

    def get_x(self) -> int | None:
        return self.__x

    def get_y(self) -> int | None:
        return self.__y

    def is_completed(self) -> bool:
        if self.__x is not None and self.__y is not None:
            self.__completed = True
        return self.__completed

    def get_self_coordinates(self) -> bool:
        for parent in self.__parents:
            if not parent.is_completed():
                return False

        if self.__parent_link == "between":
            parent_1 = self.__parents[0]
            parent_2 = self.__parents[0]
            self.__x: int = (parent_1.get_x() + parent_2.get_x()) / 2  # ty: ignore[unsupported-operator]
            self.__y: int = (parent_1.get_y() + parent_2.get_y()) / 2  # ty: ignore[unsupported-operator]

        elif self.__parent_link is not None:
            self.__x: int = parent.get_x() + self.__parent_link()[0]  # ty: ignore[call-non-callable]
            self.__y: int = parent.get_y() + self.__parent_link()[1]  # ty: ignore[call-non-callable]

        return self.is_completed()

    def check_parents(self):
        pass
