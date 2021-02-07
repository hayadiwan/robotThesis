import sys, copy, re, math
import numpy as np

class averageRMSECompare:
	def __init__(self, errorFile, N, directory, matrixOrNot, onlyEdges):
		self.errorFile = directory + "/" + errorFile
		self.N = int(N)
		self.directory = directory
		self.matrixOrNot = int(matrixOrNot)
		self.onlyEdges = int(onlyEdges)

		self.sortData()

	#compares two average values and returns (bestEdge, bestAvg)
	def compareAverages(self, firstEdge, secondEdge, avgOne, avgTwo):
		if avgOne < avgTwo:
			return(firstEdge, avgOne)

		return (secondEdge, avgTwo)

	#calculates averages and returns best one
	def findBestEdge(self, firstTable, secondTable, firstEdge, secondEdge, L, keyword, correct):
		#gets average values for first and second edge
		avgOne = self.getAvg(firstTable, correct, L)
		avgTwo = self.getAvg(secondTable, correct, L)

		#writes information to file to be ranked later
		filename = "finishedSim/n" + str(self.N) + "/" + keyword + "List.csv"
		file = open(filename, "a")
		file.write(firstEdge+"\n")
		file.write(str(avgOne) + "\n")	
		file.write(secondEdge+"\n")
		file.write(str(avgTwo) + "\n")

		return self.compareAverages(firstEdge, secondEdge, avgOne, avgTwo)

	#converts matrix to an asymetric matrix
	def convertToAsymMatrix(self, table, edge):
		L = np.zeros([self.N, self.N], dtype = float)

		#if we are looking at only edges we need to read matrix from initialCond file 
		if(self.onlyEdges == 1):
			splitLine = edge.split(" ")
			initialCondFile = "initialCond_" + splitLine[4][:-1] + splitLine[2] + "_" + splitLine[3][-1]

			splitDir = self.directory.split("/")

			#read in lines from initialCond file
			with open(splitDir[0] + "/" + splitDir[1] + "/" + splitDir[2] + "/" + initialCondFile + "/" + initialCondFile + ".csv") as file:
				init = file.readlines()
			init = [x.strip() for x in init]

			#find initial distance adjacency matrix
			index = init.index("initial distances:")

			tempIndex = 0
			#go through initial distance matrix and wherever there is an edge change 0 to 1 in L
			for i in range (index + 1, index + 1 + self.N):
				splitLine = init[i].split(",")

				for j in range (self.N):
					if float(splitLine[j]) != 0:
						L[j][tempIndex] = 1
				tempIndex+=1
		else:
			#if looking at edge and non-edge populate L anywhere where i!=j 
			for i in range (self.N):
				for j in range(self.N):
					if L[i][j] == 0 and L[j][i] == 0 and i != j:
						L[j][i] = 1

		return L

	#calculates average of passed in table of values
	def getAvg(self, table, correct, L):
		avg = 0

		#if correct is false we are looking at a full matrix otherwise we are looking @ list of numbers
		if correct == False:
			bound = self.N
			#if only looking at edges and non-edges we want half of matrix - n (when i == j)
			if self.onlyEdges == 0:
				denom = (math.pow(self.N, 2)-self.N) / 2
			else:
				#if looking at only edges we want 2n - 3 as denom
				denom = (self.N * 2) - 3
		else:
			bound = 1
			denom = self.N

		#adds all values to avg
		for i in range (bound):
			for j in range (self.N):
				if correct == True or L[i][j] == 1:
					if float(table[i][j]) != 0 or correct == True:
						avg+=float(table[i][j])
					else:
						avg+=float(table[j][i])

		#finishes average calculation
		avg = avg / denom

		return avg

	def sortData(self):
		correct = False
		errorWord = "rmse"

		#identifies which error file we are looking at
		if "error" in self.errorFile or "Error" in self.errorFile:
			keyword = "bestAvgErrorRmse"
		elif "correct" in self.errorFile or "Correct" in self.errorFile:
			keyword = "bestAvgRmseCorrect"
			correct = True
		else:
			keyword = "bestAvgRmse"

		if self.onlyEdges == 1:
			keyword+="OnlyEdges"
		 
		#reads in lines of file passed in
		with open(self.errorFile) as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		firstEdge = content[0]
		bestEdge = firstEdge
		secondEdge = ""
		avgOne, avgTwo, bestAvg = 0, 0, 0
		firstTable, secondTable, L = [], [], []

		#reads the file that contains list of all the valid simulations
		route = "finishedSim/n" + str(self.N) + "/finishedRoute.txt"
		with open(route) as file:
			routeContent = file.readlines()
		routeContent = [x.strip() for x in routeContent]

		#get height of the matrix
		if self.matrixOrNot == 1 or correct == True:
			addLines = 1
		else:
			addLines = self.N

		#reads in first matrix
		if self.matrixOrNot == 0:
			for i in range (1, addLines+1):
				splitLine = content[i].split(",")
				firstTable.append(splitLine)

			if correct == True:
				if self.onlyEdges == 1:
					bestAvg = self.getAvg(firstTable, correct, L)
				else:
					bestAvg = self.getAvg(firstTable, correct, L)
			else:
				L = self.convertToAsymMatrix(firstTable, firstEdge)
				bestAvg = self.getAvg(firstTable, correct, L)
		else: 
			avgOne = float(content[1])
			bestAvg = avgOne

				#if there is only one matrix return the only edge there
		if addLines+2 >= len(content):
			bestEdge = firstEdge
		else:
			for i in range (addLines+1, len(content)):
				content[i] = content[i].lower()

				if (errorWord in content[i]) and ("Best" not in content[i-1]):
					splitLine = content[i].split(" ")
					initialCondFile = "initialCond_" + splitLine[4][:-1] + splitLine[2] + "_" + splitLine[3][-1] + ".csv"

					if initialCondFile in routeContent:
						if self.matrixOrNot == 0:
							#read in second matrix if is a valid simulation
							for j in range (i+1, i+addLines+1):
								splitLine = content[j].split(",")
								secondTable.append(splitLine)

							secondEdge = content[i]

							#identifies best edge by comparing the first/second matrix read in
							bestEdge, bestAvg = self.findBestEdge(firstTable, secondTable, firstEdge, secondEdge, L, keyword, correct)
						else:
							#if matrixOrNot == 1 then we just need to compare average values (no matrices)
							secondEdge = content[i]
							avgTwo = float(content[i+1])
							if avgOne > avgTwo:
								bestEdge = secondEdge
								bestAvg = avgTwo
							else:
								bestAvg = avgOne

						#always have the first edge = best edge so that you can read in a second edge
						if bestEdge == firstEdge:
							secondEdge = ""
							secondTable = []
							avgTwo = 0
						else:
							firstEdge = copy.copy(secondEdge)
							firstTable = copy.copy(secondTable)
							avgOne = avgTwo

						secondEdge = ""
						secondTable = []
						avgTwo = 0

		splitDir = self.directory.split("/")

		#new directory for the files on which best edge data/label are being written
		if len(splitDir) > 2:
			self.directory = ""
			for i in range(0, len(splitDir)-1):
				self.directory+=(splitDir[i] + "/")

			#writes best edge and it's corresponding average value to new file
			matrixFile = open(self.directory + "/" + keyword + ".csv", "a")
			matrixFile.write(bestEdge + "\n")
			matrixFile.write(str(bestAvg) + "\n")

		#writes the edge and it's value to a list that will evantually be ranked
		filename = "finishedSim/n" + str(self.N) + "/" + keyword + "List.csv"
		file = open(filename, "a")
		file.write(bestEdge+"\n")
		file.write(str(bestAvg) + "\n")

		#write best edge label to current file
		openFile = open(self.errorFile, "a")
		bestEdge = bestEdge.split("_")[1]
		bestEdge = bestEdge.split(":")[0]
		openFile.write("\n\nBest Edge:\n" + bestEdge)

if __name__ == '__main__':
    averageRMSECompare(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])