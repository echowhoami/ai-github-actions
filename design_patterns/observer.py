class Subject:
    def __init__(self):
        self._observers = []
        self._state = None

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer):
        try:
            self._observers.remove(observer)
        except ValueError:
            pass

    def notify(self):
        for observer in self._observers:
            observer.update(self._state)

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, state):
        self._state = state
        self.notify()

class Observer:
    def __init__(self, name):
        self.name = name

    def update(self, state):
        print(f"Observer {self.name} received state update: {state}")

if __name__ == "__main__":
    subject = Subject()

    observer1 = Observer("Observer1")
    observer2 = Observer("Observer2")

    subject.attach(observer1)
    subject.attach(observer2)

    print("Setting state to 'State 1'")
    subject.state = "State 1"

    subject.detach(observer1)

    print("\nSetting state to 'State 2'")
    subject.state = "State 2"
