import sys

class bestIteration:
	def __init__(self, directory):
		self.directory = directory

		self.compareIterations()

	def compareIterations(self):
		#opens file with list of iterations
		with open(self.directory + "/iterationsTaken.csv") as file:
			content = file.readlines()
		content = [x.strip() for x in content]

		#takes first edge and iterations taken to compare against
		bestEdge = content[0]
		bestIter = int(content[1])

		for i in range(2, len(content)):
			tempEdge = ""
			tempIter = 0

			#reads in iterations taken one at a time and compares them (best one has smaller iteration)
			if "iterations" in content[i]:
				tempEdge = content[i]
				tempIter = int(content[i+1])

				if tempIter < bestIter:
					bestIter = tempIter
					bestEdge = tempEdge

		#writes best edges and iterations taken to a new file (to be compared at next level)
		iterFile = open(self.directory + "/iterationsTaken.csv", "a")

		bestEdge = bestEdge.split("_")[1]
		bestEdge = bestEdge.split(":")[0]

		iterFile.write("Best Edge:\n")
		iterFile.write(bestEdge)

		splitDir = self.directory.split("/")
		newDir = ""

		if len(splitDir) > 2:
			for i in range (0, len(splitDir)-1):
				newDir+=(splitDir[i] + "/")

			#writes best edge and iterations on current file
			file = open(newDir + "iterationsTaken.csv", "a")
			file.write("iterations taken for _" + bestEdge + ":\n")
			file.write(str(bestIter) + "\n")

if __name__ == '__main__':
    bestIteration(sys.argv[1])