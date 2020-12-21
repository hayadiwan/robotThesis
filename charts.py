import matplotlib.pyplot as plt
import numpy as np
import sys

class charts:
	def __init__(self, N, directory):
		self.N = int(N)
		self.directory = directory
		self.drawChart()

	def drawChart(self):
		with open(self.directory + "/lfPos.csv") as f:
		    positions = f.readlines()
		positions = [x.strip() for x in positions] 

		with open(self.directory + "/correctPos.csv") as f:
		    correct = f.readlines()
		correct = [x.strip() for x in correct] 

		xPosLists = [[] for i in range(0, self.N)]
		yPosLists = [[] for i in range(0, self.N)]

		xCorLists = [[] for i in range(0, self.N)]
		yCorLists = [[] for i in range(0, self.N)]

		adjustment = self.N + 2

		for i in range(adjustment, len(positions)):
			if "iteration" in positions[i]:
				for i in range(i+1, i+5):
					splitLinePos = positions[i].split(",")
					splitLineCor = correct[i-adjustment].split(",")

					index = int(splitLinePos[1][-1])
					xPosLists[index].append(float(splitLinePos[2]))
					yPosLists[index].append(float(splitLinePos[3]))

					xCorLists[index].append(float(splitLineCor[2]))
					yCorLists[index].append(float(splitLineCor[3]))

		for i in range(self.N):
			plt.figure()
			plt.xlabel('x-coordinates')
			plt.ylabel('y-coordinates')
			measured = plt.plot(xPosLists[i], yPosLists[i], 'b--', label='Measured')
			correct = plt.plot(xCorLists[i], yCorLists[i], 'r--', label='Correct')
			plt.legend()
			plt.savefig(self.directory + "/robot" + str(i) + ".png")

if __name__ == '__main__':
    charts(sys.argv[1], sys.argv[2])