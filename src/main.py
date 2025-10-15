from __future__ import annotations


class Person:
    name: str | None = None

    def set_name(self, name: str) -> None:
        self.name = name


def main() -> None:
    vlad = Person()
    if vlad.name is not None:
        print(vlad.name.capitalize())

    print("Hello from test-autom!")


if __name__ == "__main__":
    main()
