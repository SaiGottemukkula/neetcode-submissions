class TreeMap:
    
    def __init__(self):
        self.__d = {}


    def insert(self, key: int, val: int) -> None:
        self.__d[key] = val


    def get(self, key: int) -> int:
        for index in self.__d:
            if index == key:
                return self.__d[key]
        return -1

    def getMin(self) -> int:
        if len(self.__d) == 0:
            return -1
        l = []
        for k in self.__d:
            l.append(k)
        m = min(l)
        return self.__d[m]

    def getMax(self) -> int:
        if len(self.__d) == 0:
            return -1
        l = []
        for k in self.__d:
            l.append(k)
        m = max(l)
        return self.__d[m]

    def remove(self, key: int) -> None:
        self.__d.pop(key, 0)

    def getInorderKeys(self) -> List[int]:
        l = []
        for k in self.__d:
            length = len(l)
            if (length == 0):
                l.append(k)
                continue
            if (length == 1):
                if (l[0] < k):
                    l.append(k)
                else:
                    l.insert(0, k)
                continue
            if k > l[-1]:
                l.append(k)
                continue
            if k < l[0]:
                l.insert(0, k)
                continue
            inserted = False
            for i in range(len(l)-1):
                j = i+1
                while j < len(l):
                    if k > l[i] and k < l[j]:
                        l.insert(j, k)
                        inserted = True
                        break
                    j = j+1
                if inserted:
                    break
                
            
        return l
