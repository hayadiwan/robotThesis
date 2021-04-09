import sys
import numpy as np
import copy
import math

class rankResults:
	def __init__(self, N):
		self.N = int(N)

		#rank all individual error files
		self.rank("avgErrorRmseList.csv")
		self.rank("avgRmseCorrectList.csv")
		self.rank("avgRmseList.csv")
		self.rank("avgErrorRmseOnlyEdgesList.csv")
		self.rank("avgRmseOnlyEdgesList.csv")
		self.rank("percentErrorList.csv")
		self.rank("percentErrorOnlyEdgesList.csv")

	#reads content in a file, cleans it, returns it
	def readContent(self, filename):
		with open(filename) as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		return content

	def rank(self, errorFile):
		# identifies filename base
		if "error" in errorFile or "Error" in errorFile:
			if "percentError" in errorFile:
				keyword = "percentError"
			else:
				keyword = "avgErrorRmse"
		elif "correct" in errorFile or "Correct" in errorFile:
			keyword = "avgRmseCorrect"
		else:
			keyword = "avgRmse"

		if "OnlyEdges" in errorFile:
			keyword+="OnlyEdges"

		#reads in values to rank
		directory = "finishedSim/n" + str(self.N)
		# directory = "n" + str(self.N)
		content = self.readContent(directory + "/" + errorFile)

		visited = []
		graphNames = []

		#goes through values to rank and appends (RMSD value, edge name) to list
		for i in range(len(content)):
			if i % 2 == 1:
				graphNames.append((float(content[i]), content[i-1]))

		#sorts values in list (smallest --> largest RMSD value)
		graphNames.sort()

		tempList = []

		file = open(directory + "/" + keyword + "Ranking.csv", "a")

		#writes edges and their RMSD values in ascending order to file
		#only writes edges once 
		for i in graphNames:
			if i not in tempList:
				file.write(i[1] + "\n")
				file.write(str(i[0]) + "\n")
				tempList.append(i)

if __name__ == '__main__':
    rankResults(sys.argv[1])
