class Deque:
    
    def __init__(self):
        self.__l = []



    def isEmpty(self) -> bool:
        return len(self.__l) == 0

    def append(self, value: int) -> None:
        self.__l.append(value)

    def appendleft(self, value: int) -> None:
        self.__l.insert(0, value)

    def pop(self) -> int:
        if len(self.__l) == 0:
            return -1
        l = self.__l[len(self.__l)-1]
        self.__l.pop()
        return l
        

    def popleft(self) -> int:
        if len(self.__l) == 0:
            return -1
        l = self.__l[0]
        self.__l.pop(0)
        return l        
