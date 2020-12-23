import sys
import numpy as np
import copy

class sortResults:
	def __init__(self, errorFile, N, directory):
		self.errorFile = directory + "/" + errorFile
		self.N = int(N)
		self.directory = directory

		self.sortData()

	def findBestRMSEEdge(self, firstEdge, secondEdge, firstTable, secondTable, addLines):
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
			for j in range(self.N):
				if j != leaderOne:
					tempOne.append(firstTable[i][j])
				if j != leaderTwo:
					tempTwo.append(secondTable[i][j])
			newFirstList.append(tempOne)
			newSecondList.append(tempTwo)

		#counts number of times each graph did better than the other
		for i in range(addLines):
			for j in range(self.N-1):
				if newFirstList[i][j] != "" and newSecondList[i][j] != "":
					if float(newFirstList[i][j]) < float(newSecondList[i][j]):
						countFirst+=1
					else:
						countSecond+=1

		#compares counts and returns the one that did better overall
		if countFirst > countSecond:
			return firstEdge

		return secondEdge

	def findBestEdge(self, upperBound, firstTable, secondTable, firstEdge, secondEdge, addLines):
		L = np.zeros([self.N, self.N], dtype = float)

		countFirst = 0
		countSecond = 0

		#counts number of times each graph did better than the other
		for i in range(addLines):
			for j in range (upperBound):
				if firstTable[i][j] != "" and secondTable[i][j] != "" and i != j:
					if L[i][j] == 0 and L[j][i] == 0:
						if float(firstTable[i][j]) < float(secondTable[i][j]):
							countFirst+=1
						else:
							countSecond+=1
					L[i][j] = 1

		#compares counts and returns the one that did better overall
		if countFirst > countSecond:
			return firstEdge

		return secondEdge

	def sortData(self):
		correct = False

		#identifies which error file we are looking at
		if "error" in self.errorFile:
			keyword = "errors"
		elif "rmseCorrect" in self.errorFile or "RMSECorrect" in self.errorFile:
			keyword = "RMSE"
			correct = True
		else:
			keyword = "rmse"
		 
		#reads in lines of file passed in
		with open(self.errorFile) as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		startIndex = 0
		firstEdge = content[startIndex]
		firstTable = []
		secondTable = []

		#get height of the matrix
		if correct == True:
			addLines = 1
		else:
			addLines = self.N

		#reads in first matrix
		for i in range (startIndex+1, startIndex+addLines+1):
			splitLine = content[i].split(",")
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
						secondTable.append(splitLine)

					secondEdge = content[i]

					#identifies best edge by comparing the first/second matrix read in
					if correct == True:
						bestEdge = self.findBestRMSEEdge(firstEdge, secondEdge, firstTable, secondTable, addLines)
					else:
						bestEdge = self.findBestEdge(self.N, firstTable, secondTable, firstEdge, secondEdge, addLines)

					#always have the first edge = best edge so that you can read in a second edge
					if bestEdge == firstEdge:
						secondEdge = ""
						secondTable = []
					else:
						firstEdge = copy.copy(secondEdge)
						firstTable = copy.copy(secondTable)
						secondEdge = ""
						secondTable = []

		splitDir = self.directory.split("/")

		#new directory for the files on which best edge data/label are being written
		if len(splitDir) > 1:
			self.directory = ""
			for i in range(0, len(splitDir)-1):
				self.directory+=(splitDir[i] + "/")

			if correct == True:
				matrixFile = open(self.directory + "/" + "best" + keyword + "Correct.csv", "a")
			else:
				matrixFile = open(self.directory + "/" + "best" + keyword + ".csv", "a")
			matrixFile.write(bestEdge + "\n")

			#write best edge data to file
			count = 0
			for i in firstTable:
				for j in i:
					if j != "":
						matrixFile.write(j + ",")
				count+=1
				matrixFile.write("\n")
			matrixFile.write("\n")

		#write best edge label to file
		openFile = open(self.errorFile, "a")
		bestEdge = bestEdge.split("_")[1]
		bestEdge = bestEdge.split(":")[0]
		openFile.write("\n\nBest Edge:\n" + bestEdge)

if __name__ == '__main__':
    sortResults(sys.argv[1], sys.argv[2], sys.argv[3])
