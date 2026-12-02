class DynamicArray:
    
    def __init__(self, capacity: int):
        self.__l = []
        self.__capacity = capacity


    def get(self, i: int) -> int:
        return self.__l[i]


    def set(self, i: int, n: int) -> None:
        self.__l[i] = n

    def pushback(self, n: int) -> None:
        if (len(self.__l) == self.__capacity):
            self.resize()

        self.__l.append(n)

    def popback(self) -> int:
        return self.__l.pop()

    def resize(self) -> None:
        self.__capacity *= 2


    def getSize(self) -> int:
        return len(self.__l)
    
    def getCapacity(self) -> int:
        return self.__capacity