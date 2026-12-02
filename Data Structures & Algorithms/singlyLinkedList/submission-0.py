class LinkedList:
    
    def __init__(self):
        self.__l = []

    
    def get(self, index: int) -> int:
        if index < len(self.__l):
            return self.__l[index]
        return -1
        

    def insertHead(self, val: int) -> None:
        self.__l.insert(0, val)

    def insertTail(self, val: int) -> None:
        self.__l.append(val)

    def remove(self, index: int) -> bool:
        for i in range(len(self.__l)):
            if i == index:
                self.__l.pop(index)
                return True
        return False

    def getValues(self) -> List[int]:
        return self.__l
