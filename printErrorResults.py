import sys

class printErrorResults:
	def __init__(self, distFile, correctPosFile, initConditions, N, graphNumber, pointSet):
		#initialize all variables
		self.distFile = distFile
		self.correctPosFile = correctPosFile
		self.initConditions = initConditions
		self.N = int(N)
		self.graphNumber = graphNumber
		self.pointSet = pointSet

		self.printAllToFile()

	def writeMatrixToFile(self, file, keyword, content, index, addOnString):
		#writes label to file
		#i.e. "averages for _graph1 rand1 edge01:"
		file.write(keyword + " for " + addOnString)

		#goes through matrix and writes values to file
		for i in range(index+1, index + self.N + 1):
			splitLine = content[i].split(",")
			for j in splitLine:
				file.write(j + ",")
			file.write("\n")
		file.write("\n")

	def readFile(self, filename):
		#reads in file and strips characters like '\n'
		with open(filename) as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		#returns list of file contents
		return content

	def printAllToFile(self):
		#open all 4 data files
		avgFile = open("averageDist" + self.graphNumber + ".csv", "a")
		errorFile = open("errorDist" + self.graphNumber + ".csv", "a")
		rmseFile = open("rmseDist" + self.graphNumber + ".csv", "a")
		rmseCorrect = open("rmseCorrect" + self.graphNumber + ".csv", "a")

		#read in data from initial conditions file and all data files
		init = self.readFile(self.initConditions)
		distLines = self.readFile(self.distFile)
		correctPos = self.readFile(self.correctPosFile)

		#identifies leader and co-leader from initial conditions file
		leader = init[init.index("Leader:")+1]
		co = init[init.index("Co-leader:")+1]

		#add on string is the label for each graph that appears on the file so it is clear which graph is being observed
		#i.e. "averages for _graph1 rand1 edge01:"
		addOnString = self.graphNumber + " " + self.pointSet + " edge" + leader + co + ":\n"

		#writes data matrix to each of the files for average distance, error distance, rmse distance
		index = distLines.index("average:")
		self.writeMatrixToFile(avgFile, "averages", distLines, index, addOnString)

		index = distLines.index("error:")
		self.writeMatrixToFile(errorFile, "errors", distLines, index, addOnString)

		index = distLines.index("RMSE:")
		self.writeMatrixToFile(rmseFile, "rmse", distLines, index, addOnString)

		#writes the RMSE value for how far vertex is from correct positition to file 
		#note: this is done separately because it's not a matrix in file (it's just one line)
		rmseCorrect.write("RMSE for " + addOnString)
		index = correctPos.index("RMSE DISTANCE VALUES:")
		splitLine = correctPos[index+1].split(",")
		for i in splitLine:
			rmseCorrect.write(i + ",")
		rmseCorrect.write("\n\n")

if __name__ == '__main__':
    printErrorResults(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])


