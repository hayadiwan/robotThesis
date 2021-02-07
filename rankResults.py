import sys
import numpy as np
import copy
import math


class rankResults:
	def __init__(self, N):
		self.N = int(N)

		#rank all individual error files
		self.rank("bestAvgErrorRmseList.csv")
		self.rank("bestAvgRmseCorrectList.csv")
		self.rank("bestAvgRmseList.csv")
		self.rank("bestAvgErrorRmseOnlyEdgesList.csv")
		self.rank("bestAvgRmseOnlyEdgesList.csv")

	#reads content in a file, cleans it, returns it
	def readContent(self, filename):
		with open(filename) as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		return content

	def rank(self, errorFile):
		#identifies filename base
		if "error" in errorFile or "Error" in errorFile:
			keyword = "bestAvgErrorRmse"
		elif "correct" in errorFile or "Correct" in errorFile:
			keyword = "bestAvgRmseCorrect"
		else:
			keyword = "bestAvgRmse"

		if "OnlyEdges" in errorFile:
			keyword+="OnlyEdges"

		#reads in values to rank
		directory = "finishedSim/n" + str(self.N)
		content = self.readContent(directory + "/" + keyword + "List.csv")

		visited = []
		graphNames = []

		#goes through values to rank and appends (RMSD value, edge name) to list
		for i in range(len(content)):
			if i % 2 == 1:
				graphNames.append((float(content[i]), content[i-1]))

		#sorts values in list (smallest --> largest RMSD value)
		graphNames.sort()

		tempList = []

		file = open(directory + "/" + keyword + "ListRanking.csv", "a")

		#writes edges and their RMSD values in ascending order to file
		#only writes edges once 
		for i in graphNames:
			if i not in tempList:
				file.write(i[1] + "\n")
				file.write(str(i[0]) + "\n")
				tempList.append(i)

if __name__ == '__main__':
    rankResults(sys.argv[1])