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
    Questions = []

    try:
        File = open(FileName, "r")

        Text = File.readline().strip()

        while Text != "":
            Answer = File.readline().strip()
            Points = int(File.readline().strip())

            NewQuestion = Question(Text, Answer, Points)
            Questions.append(NewQuestion)

            Text = File.readline().strip()

        File.close()

        return Questions

    except FileNotFoundError:
        print("File not found")
        return []

# Exercise 3
def WritePlayers(FileName, Players):
    try:
        File = open(FileName, "w")

        for i in Players:
            File.write(i[0] + "\n")
            File.write(str(i[1]) + "\n")

        File.close()
        return True

    except:
        print("Cannot save")
        return False


# Exercise 4
def ReadEmployees(FileName):
    # Write your code here
    pass
