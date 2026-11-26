class Time:
    def __init__(self):
        self.__hour = int(input("Enter hour: "))
        self.__minute = int(input("Enter minute: "))
        self.__second = int(input("Enter second: "))

    def __add__(self, other):
        t1 = self.__hour * 3600 + self.__minute * 60 + self.__second
        t2 = other.__hour * 3600 + other.__minute * 60 + other.__second
        total = t1 + t2
        h = total // 3600
        m = (total % 3600) // 60
        s = total % 60
        print("Sum of time:", h, ":", m, ":", s)
print("First Time")
t1 = Time()
print("Second Time")
t2 = Time()

t1 + t2

