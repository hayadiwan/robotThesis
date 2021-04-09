import sys, math
import numpy as np

class makeLists:
	def __init__(self, N):
		self.N = int(N)
		self.onlyEdges = 0
		self.directoryStart = "finishedSim/n" + str(self.N)
		# self.directoryStart ="n" + str(self.N)

		self.goThroughValidSim()

	def goThroughValidSim(self):
		#read in finishedRoute.txt to see valid simulations
		route = self.directoryStart + "/finishedRoute.txt"
		with open(route) as file:
			routeContent = file.readlines()
		routeContent = [x.strip() for x in routeContent]

		# print(len(routeContent))

		#go through all valid simulations
		for i in routeContent:
			#get initialCond folder
			splitDir = i.split(".csv")[0]

			#get individual data pieces from initialCond line
			splitLine = splitDir.split("_")

			#instantiates initialCond directory and directory for error files
			initDirectory = self.directoryStart + "/rand" + splitLine[3] + "/" + splitDir + "/" + i
			directory = self.directoryStart + "/rand" + splitLine[3] + "/_" + splitLine[2] + "/"

			#name of the formation we are looking for 
			edgeName = "_" + splitLine[2] + " rand" + splitLine[3] + " " + splitLine[1]

			#3 error files to look through
			filename1 = "rmseCorrect_" + splitLine[2] + ".csv"
			filename2 = "rmseError.csv"
			filename3 = "rmseDist_" + splitLine[2] + ".csv"
			filename4 = "errorDist_" + splitLine[2] + ".csv"

			#goes through (edges & non edges) and only edges
			for i in range (2):
				self.onlyEdges = i

				#correct pos is excluded from edge/non-edge because it's realted to V not E
				if self.onlyEdges == 0:
					# filenames = [((filename4, "errors", self.N))]
					filenames = [(filename1, "RMSE", 0), (filename2, "rmse", self.N), (filename3, "rmse", self.N), (filename4, "errors", self.N)]
				else:
					# filenames = [((filename4, "errors", self.N))]
					filenames = [(filename2, "rmse", self.N), (filename3, "rmse", self.N), (filename4, "errors", self.N)]

				#instantiate starting matrix
				L = self.readInit(initDirectory)

				#goes through 3 error files for each valid simulation
				for j in filenames:
					self.readErrorFile(edgeName, j[0], j[1], directory, j[2], L)

	def readInit(self, initDirectory):
		L = np.zeros([self.N, self.N], dtype = float)

		#want to read adj matrix from initialCond file if only looking at edges
		if self.onlyEdges == 1:
			#read in lines from initialCond file
			with open(initDirectory) as file:
				init = file.readlines()
			init = [x.strip() for x in init]
			# init = [x.replace(",", "") for x in init]

			#find initial distance adjacency matrix
			# index = init.index("initial distances:")
			index = [idx for idx, s in enumerate(init) if 'initial distances:' in s][0]

			# print(initDirectory)

			tempIndex = 0
			#go through initial distance matrix and wherever there is an edge change 0 to 1 in L
			for i in range (index + 1, index + 1 + self.N):
				splitLine = init[i].split(",")
				# print(splitLine)

				for j in range (self.N):
					if float(splitLine[j]) != 0:
						L[j][tempIndex] = 1
				tempIndex+=1
		else:
			#otherwise we want to add all non-zero values
			L = np.ones([self.N, self.N], dtype = float)

		return L

	def readErrorFile(self, edgeName, filename, keyword, directory, upperBound, L):
		#read in error file
		# print(directory + filename)
		with open(directory + filename) as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		correct = False

		#sets up name for file we are writing to
		if "error" in filename or "Error" in filename:
			if "errorDist" in filename:
				tempName = "percentError"
			else:
				tempName = "avgErrorRmse"
		elif "correct" in filename or "Correct" in filename:
			tempName = "avgRmseCorrect"
			correct = True
		else:
			tempName = "avgRmse"

		if self.onlyEdges == 1:
			tempName+="OnlyEdges"

		writeLine = ""
		avg = 0

		#identifies matrix for current valid simulation and calculates average value
		for i in content:
			if keyword in i and edgeName in i:
				writeLine = i
				index = content.index(i)

				#number of lines to read in for matrix
				addLines = self.N

				if upperBound == 0:
					addLines = 1

				table = []
				#read in matrix
				for j in range (index+1, index + 1 + addLines):
					table.append(content[j].split(","))

				#calculate average
				avg = self.getAvg(table, addLines, correct, L)

		#write formation name and corresponding average value to file
		listFilename = self.directoryStart + "/" + tempName + "List.csv"
		listFile = open(listFilename, "a")
		listFile.write(writeLine+"\n")
		listFile.write(str(avg) + "\n")

	def getAvg(self, table, upperBound, correct, L):
		avg = 0
		numValues = 0

		#goes through table and calculates sum of all values
		for i in range (upperBound):
			for j in range (self.N):
				#check to see if onlyEdge value using L
				if float(table[i][j]) != 0 and (L[i][j] == 1 or L[j][i] == 1):
					numValues+=1
					avg+=float(table[i][j])
		#divides by number of values added
		avg = avg / numValues

		return avg

if __name__ == '__main__':
    makeLists(sys.argv[1])