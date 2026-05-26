"""Singleton pattern example."""


class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


if __name__ == "__main__":
    a = Singleton()
    b = Singleton()
    assert a is b, "Singleton instances must be identical"
    print("ok")
