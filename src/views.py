from abc import ABC, abstractmethod

class BaseView(ABC):
    @abstractmethod
    def show_message(self):
        pass
    @abstractmethod
    def get_input(self):
        pass

class ConsoleView(BaseView):
    def show_message(self, message):
        print(message)

    def get_input(self, input):
        return input(input)
