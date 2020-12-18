import sys
import numpy as np
import copy

def findBestRMSEEdge():
	countFirst = 0
	countSecond = 0

	#gets leader of both graphs being observed 
	leaderOne = int(firstEdge.split(" ")[4][4])
	leaderTwo = int(secondEdge.split(" ")[4][4])

	newFirstList = []
	newSecondList = []

	#remove leader from array because leader RMSE values will be 0 always
	for i in range(addLines):
		tempOne = []
		tempTwo = []
		for j in range(N):
			if j != leaderOne:
				tempOne.append(firstTable[i][j])
			if j != leaderTwo:
				tempTwo.append(secondTable[i][j])
		newFirstList.append(tempOne)
		newSecondList.append(tempTwo)

	return findBestEdge(N-1, newFirstList, newSecondList, True)

def findBestEdge(upperBound, firstTable, secondTable, rmseCheck):
	L = np.zeros([N, N], dtype = float)

	countFirst = 0
	countSecond = 0

	#counts number of times each graph did better than the other
	for i in range(addLines):
		for j in range (upperBound):
			if firstTable[i][j] != "" and secondTable[i][j] != "" and i != j:
				if ((L[i][j] == 0 and L[j][i] == 0) or rmseCheck == True):
					if float(firstTable[i][j]) < float(secondTable[i][j]):
						countFirst+=1
					else:
						countSecond+=1
				L[i][j] = 1

	#compares counts and returns the one that did better overall
	if countFirst > countSecond:
		return firstEdge

	return secondEdge

errorFile = sys.argv[3] + "/" + sys.argv[1]
N = int(sys.argv[2])
directory = sys.argv[3]
rmseCorrect = sys.argv[4]

correct = False

#identifies which error file we are looking at
if "error" in errorFile:
	keyword = "errors"
elif "rmseCorrect" in errorFile or "RMSECorrect" in errorFile:
	keyword = "RMSE"
	correct = True
else:
	keyword = "rmse"
 
#reads in lines of file passed in
with open(errorFile) as file:
	content = file.readlines()
content = [x.strip() for x in content]

startIndex = 0
firstEdge = content[startIndex]
firstTable = []
secondTable = []

#get height of the matrix
if correct == True:
	addLines = 3
else:
	addLines = N

#reads in first matrix
for i in range (startIndex+1, startIndex+addLines+1):
	splitLine = content[i].split(",")
	if correct == True:
		splitLine = splitLine[1:]
	firstTable.append(splitLine)

#if there is only one matrix return the only edge there
if startIndex+addLines+2 >= len(content):
	bestEdge = firstEdge
else:
	for i in range (startIndex+addLines+1, len(content)):
		#identifies second matrix
		if keyword in content[i]:
			for j in range (i+1, i+addLines+1):
				splitLine = content[j].split(",")

				if correct == True:
					splitLine = splitLine[1:]

				secondTable.append(splitLine)

			secondEdge = content[i]

			#identifies best edge by comparing the first/second matrix read in
			if correct == True:
				bestEdge = findBestRMSEEdge()
			else:
				bestEdge = findBestEdge(N, firstTable, secondTable, False)

			#always have the first edge = best edge so that you can read in a second edge
			if bestEdge == firstEdge:
				secondEdge = ""
				secondTable = []
			else:
				firstEdge = copy.copy(secondEdge)
				firstTable = copy.copy(secondTable)
				secondEdge = ""
				secondTable = []

splitDir = directory.split("/")

#new directory for the files on which best edge data/label are being written
if len(splitDir) > 1:
	directory = ""
	for i in range(0, len(splitDir)-1):
		directory+=(splitDir[i] + "/")

	if correct == True:
		matrixFile = open(directory + "/" + "best" + keyword + "Correct.csv", "a")
	else:
		matrixFile = open(directory + "/" + "best" + keyword + ".csv", "a")
	matrixFile.write(bestEdge + "\n")

	#write best edge data to file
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

#write best edge label to file
openFile = open(errorFile, "a")
bestEdge = bestEdge.split("_")[1]
bestEdge = bestEdge.split(":")[0]
openFile.write("\n\nBest Edge:\n" + bestEdge)
