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
    def ReadPlayers(FileName):
        Players = []

        try:
            File = open(FileName, "r")

            Name = File.readline().strip()

            while Name != "":
                Score = int(File.readline().strip())

                Players.append([Name, Score])

                Name = File.readline().strip()

            File.close()

            return Players

        except FileNotFoundError:
            print("File not found")
            return []


# Exercise 2
def ReadQuestions(FileName):
    # Write your code here
    pass


# Exercise 3
def WritePlayers(FileName, Players):
    # Write your code here
    pass


# Exercise 4
def ReadEmployees(FileName):
    # Write your code here
    pass
