import matplotlib.pyplot as plt
import numpy as np
import sys, copy

class getSpreadsheetValues:
	def __init__(self, embedding):
		self.embedding = int(embedding)

		#list of all compiled average RMSD value files to look through
		directory1 = "Ranking/bestAvgRmseCorrectListRanking.csv"
		directory2 = "Ranking/OnlyEdges/bestAvgErrorRmseOnlyEdgesListRanking.csv"
		directory3 = "Ranking/OnlyEdges/bestAvgRmseOnlyEdgesListRanking.csv"
		directory4 = "Ranking/EdgeAndNonEdge/bestAvgErrorRmseListRanking.csv"
		directory5 = "Ranking/EdgeAndNonEdge/bestAvgRmseListRanking.csv"
		directory6 = "errorListList.csv"
		directory7 = "errorListOnlyEdgesList.csv"

		#list of files
		directoryList = [directory1, directory2, directory3, directory4, directory5, directory6, directory7]

		upperNBound = 8

		file = open("errorData.csv", "w")

		#walks through error file and creates charts for each of the 5 error types
		for j in directoryList:
			#table of rmsdValues; table that contains number of formations for every (n, d) combination
			self.rmsdValues = np.zeros([9, (upperNBound-4)], dtype = float)
			self.numFormations = np.zeros([9, (upperNBound-4)], dtype = float)
			self.totalFormations = np.zeros([9, (upperNBound-4)], dtype = float)

			#fills tables above with values for n values (4, upperbound)
			for k in range(4, upperNBound):
				self.getValues(j, k)

			#average all values in rmsdValues table
			for i in range (0, 9):
				for k in range (0, (upperNBound-4)):
					if self.rmsdValues[i][k] != 0:
						self.rmsdValues[i][k] = self.rmsdValues[i][k] / self.numFormations[i][k]


			#write directory name to file
			file.write(j + "\n")

			#write RMSD tables to file
			for i in range (0, 9):
				tempString = ""
				for k in range (0, (upperNBound-4)):
					tempString+=str(self.rmsdValues[i][k]) + ","
				file.write(tempString)
				file.write("\n")

		#write the number of formations table to file
		file.write("\n")
		file.write("NUM FORMATIONS:\n")
		for i in range (0, 9):
			tempString = ""
			for k in range (0, (upperNBound-4)):
				tempString+=str(self.numFormations[i][k]) + ","
			file.write(tempString)
			file.write("\n")

		file.write("\n")
		file.write("TOTAL FORMATIONS:\n")
		for i in range (0, 9):
			tempString = ""
			for k in range (0, (upperNBound-4)):
				tempString+=str(self.totalFormations[i][k]) + ","
			file.write(tempString)
			file.write("\n")

	#reads file and returns cleaned content
	def readFile(self, filename):
		with open(filename) as file:
			content = file.readlines()
		content = [x.strip() for x in content] 
		content = [x.replace(",", "") for x in content]

		return content

	def getValues(self, directory, N):
		directoryStart = "finishedSim/n" + str(N) + "/"
		# directoryStart = "n" + str(N) + "/"
		# print(directoryStart+directory)

		#content = data file we are looking at, route = finishedRoute.txt, filenames = Filenames#.txt
		content = self.readFile(directoryStart + directory)
		route = self.readFile(directoryStart + "finishedRoute.txt")
		filenames = self.readFile(directoryStart + "Filenames" + str(self.embedding) + ".txt")

		#go through all formations under specified embedding
		for i in filenames:
			#only consider if formation is "valid formation"
			initialCondFolder = i.split(".csv")[0]
			splitLine = initialCondFolder.split("_")
			edgeName = splitLine[1]
			graphName = splitLine[2]

			#destination of initial conditions file
			initialCondDestination = directoryStart + "rand" + str(self.embedding) + "/" + initialCondFolder + "/" + i

			#read initial conditions file
			init = self.readFile(initialCondDestination)

			#gets diameter of formation
			diameter = int(init[init.index("Graph Diameter:")+1])

			# if diameter == 1 and N == 7:
			# 	print(i)
			self.totalFormations[diameter-1][N-4]+=1

			if i in route:
				#creates line to look for in data file
				if "Correct" in directory:
					lineInFile = "RMSE for _" + graphName + " rand" + str(self.embedding) + " " + edgeName + ":"
				elif "errorList" in directory:
					lineInFile = "errors for _" + graphName + " rand" + str(self.embedding) + " " + edgeName + ":"
				else:
					lineInFile = "rmse for _" + graphName + " rand" + str(self.embedding) + " " + edgeName + ":"

				#finds average RMSD value in data file
				avgRmsdVal = float(content[content.index(lineInFile)+1])

				#adds rmsd value to rmsdValues table and adds 1 to numFormations 
				self.rmsdValues[diameter-1][N-4]+=avgRmsdVal
				self.numFormations[diameter-1][N-4]+=1

if __name__ == '__main__':
    getSpreadsheetValues(sys.argv[1])

