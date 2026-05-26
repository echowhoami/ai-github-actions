class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(Singleton, cls).__new__(cls, *args, **kwargs)
        return cls._instance

if __name__ == "__main__":
    s1 = Singleton()
    s2 = Singleton()

    print(f"s1 id: {id(s1)}")
    print(f"s2 id: {id(s2)}")
    print(f"Are s1 and s2 the same instance? {s1 is s2}")
