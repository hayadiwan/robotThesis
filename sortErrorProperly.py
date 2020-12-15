import sys
import numpy as np
import copy

def findBestRMSEEdge():
	# print("in here")
	countFirst = 0
	countSecond = 0

	print(firstEdge)
	print(secondEdge)
	leaderOne = int(firstEdge.split(" ")[4][4])
	leaderTwo = int(secondEdge.split(" ")[4][4])

	# print(leaderOne)
	# print(leaderTwo)

	newFirstList = []
	newSecondList = []

	# print(firstTable)
	# print(secondTable)

	# tempOne = []
	# tempTwo = []
	for i in range(addLines):
		tempOne = []
		tempTwo = []
		for j in range(N):
			if j != leaderOne:
				# print("here")
				# print(firstTable[i][j])
				tempOne.append(firstTable[i][j])
			if j != leaderTwo:
				tempTwo.append(secondTable[i][j])
		newFirstList.append(tempOne)
		newSecondList.append(tempTwo)
		# tempOne = []
		# tempTwo = []

	# print(newFirstList)
	# print(newSecondList)

	for i in range(addLines):
		for j in range(N-1):
			if firstTable[i][j] != "" and secondTable[i][j] != "":
				if float(newFirstList[i][j]) < float(newSecondList[i][j]):
					countFirst+=1
				else:
					countSecond+=1

	if countFirst > countSecond:
		return firstEdge

	return secondEdge

def findBestEdge():
	L = np.zeros([N, N], dtype = float)

	# print(firstTable)
	# print(secondTable)

	countFirst = 0
	countSecond = 0
	for i in range(addLines):
		for j in range (N):
			if firstTable[i][j] != "" and secondTable[i][j] != "" and i != j:
				if (L[i][j] == 0 and L[j][i] == 0):
					if float(firstTable[i][j]) < float(secondTable[i][j]):
						countFirst+=1
					else:
						countSecond+=1
				L[i][j] = 1
	if countFirst > countSecond:
		return firstEdge

	return secondEdge

errorFile = sys.argv[3] + "/" + sys.argv[1]
N = int(sys.argv[2])
directory = sys.argv[3]

correct = False

# print(errorFile)

if "error" in errorFile:
	keyword = "errors"
elif "rmseCorrect" in errorFile or "bestRMSECorrect.csv" in errorFile or sys.argv[4] == 1:
	print("in here")
	keyword = "RMSE"
	correct = True
else:
	keyword = "rmse"
 
with open(errorFile) as file:
	content = file.readlines()

content = [x.strip() for x in content]

startIndex = 0
# print(content)
firstEdge = content[startIndex]

firstTable = []
secondTable = []

if correct == True:
	addLines = 3
else:
	addLines = N

for i in range (startIndex+1, startIndex+addLines+1):
	splitLine = content[i].split(",")

	if correct == True:
		splitLine = splitLine[1:]

	firstTable.append(splitLine)

# print(startIndex+addLines+2)
# print(len(content))
if startIndex+addLines+2 >= len(content):
	bestEdge = firstEdge
	# print(bestEdge)
else:
	for i in range (startIndex+addLines+1, len(content)):
		if keyword in content[i]:
			for j in range (i+1, i+addLines+1):
				splitLine = content[j].split(",")
				# print(splitLine)

				if correct == True:
					splitLine = splitLine[1:]

				secondTable.append(splitLine)

			secondEdge = content[i]

			if correct == True:
				bestEdge = findBestRMSEEdge()
			else:
				bestEdge = findBestEdge()

			if bestEdge == firstEdge:
				secondEdge = ""
				secondTable = []
			else:
				firstEdge = copy.copy(secondEdge)
				firstTable = copy.copy(secondTable)
				secondEdge = ""
				secondTable = []

splitDir = directory.split("/")

if len(splitDir) > 1:
	directory = ""
	for i in range(0, len(splitDir)-1):
		directory+=(splitDir[i] + "/")

	if correct == True:
		matrixFile = open(directory + "/" + "best" + keyword + "Correct.csv", "a")
	else:
		matrixFile = open(directory + "/" + "best" + keyword + ".csv", "a")
	matrixFile.write(bestEdge + "\n")

	count = 0
	for i in firstTable:
		if correct == True:
			if count == 0:
				matrixFile.write("x:" + ",")
			elif count == 1:
				matrixFile.write("y:" + ",")
			else:
				matrixFile.write("dist:" + ",")
		for j in i:
			if j != "":
				matrixFile.write(j + ",")
		count+=1
		matrixFile.write("\n")
	matrixFile.write("\n")

openFile = open(errorFile, "a")
bestEdge = bestEdge.split("_")[1]
bestEdge = bestEdge.split(":")[0]
openFile.write("\n\nBest Edge:\n" + bestEdge)
