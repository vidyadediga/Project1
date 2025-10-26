import random

print("Welcome to Connect Four")
print("-----------------------")

possibleLetters = ["A", "B", "C", "D", "E", "F", "G"]
gameBoard = [["" for _ in range(7)] for _ in range(6)]

rows = 6
cols = 7

def printGameBoard():
    print("\n     A    B    C    D    E    F    G  ", end="")
    for x in range(rows):
        print("\n   +----+----+----+----+----+----+----+")
        print(x, " |", end="")
        for y in range(cols):
            if gameBoard[x][y] == "🔵":
                print("", gameBoard[x][y], end=" |")
            elif gameBoard[x][y] == "🔴":
                print("", gameBoard[x][y], end=" |")
            else:
                print(" ", gameBoard[x][y], end="  |")
    print("\n   +----+----+----+----+----+----+----+")

def modifyArray(spacePicked, turn):
    gameBoard[spacePicked[0]][spacePicked[1]] = turn

def checkForWinner(chip):
    # horizontal
    for y in range(rows):
        for x in range(cols - 3):
            if gameBoard[y][x] == chip and gameBoard[y][x+1] == chip and gameBoard[y][x+2] == chip and gameBoard[y][x+3] == chip:
                print("\nGame over", chip, "wins! Thank you for playing :)")
                return True
    # vertical
    for x in range(cols):
        for y in range(rows - 3):
            if gameBoard[y][x] == chip and gameBoard[y+1][x] == chip and gameBoard[y+2][x] == chip and gameBoard[y+3][x] == chip:
                print("\nGame over", chip, "wins! Thank you for playing :)")
                return True
    # diagonal up-left
    for y in range(rows - 3):
        for x in range(3, cols):
            if gameBoard[y][x] == chip and gameBoard[y+1][x-1] == chip and gameBoard[y+2][x-2] == chip and gameBoard[y+3][x-3] == chip:
                print("\nGame over", chip, "wins! Thank you for playing :)")
                return True
    # diagonal up-right
    for y in range(rows - 3):
        for x in range(cols - 3):
            if gameBoard[y][x] == chip and gameBoard[y+1][x+1] == chip and gameBoard[y+2][x+2] == chip and gameBoard[y+3][x+3] == chip:
                print("\nGame over", chip, "wins! Thank you for playing :)")
                return True
    return False

def coordinateParser(inputString):
    coordinate = [None] * 2
    colLetter = inputString[0].upper()
    if colLetter in possibleLetters:
        coordinate[1] = possibleLetters.index(colLetter)
    else:
        print("Invalid column")
    coordinate[0] = int(inputString[1])
    return coordinate

def isSpaceAvailable(intendedCoordinate):
    if gameBoard[intendedCoordinate[0]][intendedCoordinate[1]] in ['🔴', '🔵']:
        return False
    return True

def gravityChecker(intendedCoordinate):
    spaceBelow = [intendedCoordinate[0] + 1, intendedCoordinate[1]]
    # ground level
    if spaceBelow[0] == 6:
        return True
    # check if below is filled
    if not isSpaceAvailable(spaceBelow):
        return True
    return False

leaveLoop = False
turnCounter = 0
while not leaveLoop:
    if turnCounter % 2 == 0:
        printGameBoard()
        while True:
            spacePicked = input("\nChoose a space (e.g., A5): ").strip().upper()
            try:
                coordinate = coordinateParser(spacePicked)
                if isSpaceAvailable(coordinate) and gravityChecker(coordinate):
                    modifyArray(coordinate, '🔵')
                    break
                else:
                    print("Not a valid coordinate")
            except Exception as e:
                print("Error occurred:", e, "Please try again.")
        winner = checkForWinner('🔵')
        turnCounter += 1
    else:
        # CPU turn
        while True:
            cpuChoice = random.choice(possibleLetters) + str(random.randint(0, 5))
            cpuCoordinate = coordinateParser(cpuChoice)
            if isSpaceAvailable(cpuCoordinate) and gravityChecker(cpuCoordinate):
                modifyArray(cpuCoordinate, '🔴')
                print(f"\nCPU placed at {cpuChoice}")
                break
        winner = checkForWinner('🔴')
        turnCounter += 1

    if winner:
        printGameBoard()
        break
