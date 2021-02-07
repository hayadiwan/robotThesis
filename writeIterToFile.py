import sys
import numpy as np
import copy
import math

class writeIterToFile:
	def __init__(self, directory):
		self.directory = directory

		self.writeToFile()

	def writeToFile(self):
		#opens file to read iterations taken from
		with open(self.directory + "/lfPos.csv") as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		#gets iterations taken
		iteration = content[-2].split(",")[0]

		#identifies new directory to write to
		splitDir = self.directory.split("/")
		splitInit = splitDir[-1].split("_")

		graphNum = "_" + splitInit[2]
		edgeName = graphNum + " rand" + splitInit[3] + " " + splitInit[1] + ":"

		newDir = ""

		#writes iterations taken and edge to new file (to be compared later)
		for i in range (0, len(splitDir)-1):
			newDir+=(splitDir[i] + "/")
		newDir+=graphNum

		iterFile = open(newDir + "/iterationsTaken.csv", "a")

		iterFile.write("iterations taken for " + edgeName + "\n")
		iterFile.write(iteration + "\n")

if __name__ == '__main__':
    writeIterToFile(sys.argv[1])
