class Question:
    def __init__(self, Text, Answer, Points):
        self.__Text = Text
        self.__Answer = Answer
        self.__Points = Points

    def GetText(self):
        return self.__Text

    def GetAnswer(self):
        return self.__Answer

    def GetPoints(self):
        return self.__Points


# Exercise 1
def ReadPlayers(FileName):
    Players = []
    try:
        file = open(FileName, "r")

        Name = file.readline().strip()

        while Name != "":
            Score = int(file.readline().strip())

            Players.append([Name, Score])

            Name = file.readline().strip()

        file.close()

        return Players

    except FileNotFoundError:
        print("File not found")
        return []


# Exercise 2
def ReadQuestions(FileName):
    Questions = []

    try:
        file = open(FileName, "r")

        Text = file.readline().strip()

        while Text != "":
            Answer = file.readline().strip()
            Points = int(file.readline().strip())

            NewQuestion = Question(Text, Answer, Points)
            Questions.append(NewQuestion)

            Text = file.readline().strip()

        file.close()

        return Questions

    except FileNotFoundError:
        print("File not found")
        return []


# Exercise 3
def WritePlayers(FileName, Players):
    try:
        file = open(FileName, "w")

        for i in Players:
            file.write(i[0] + "\n")
            file.write(str(i[1]) + "\n")

        file.close()
        return True

    except:
        print("Cannot save")
        return False


# Exercise 4
def ReadEmployees(FileName):
    Employees = []

    try:
        file = open(FileName, "r")

        ID = file.readline().strip()

        while ID != "":
            Pay = float(file.readline().strip())

            Temp = file.readline().strip()

            try:
                Bonus = float(Temp)
                Title = file.readline().strip()

            except:
                Bonus = 0
                Title = Temp

            Employees.append([ID, Pay, Title, Bonus])

            ID = file.readline().strip()

        file.close()
        return Employees

    except FileNotFoundError:
        print("File not found")
        return []
