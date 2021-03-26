import matplotlib.pyplot as plt
import numpy as np
import sys

class aggregateCharts:
	def __init__(self):
		# self.diamValues = []
		# self.rmsdValues = []
		self.filename = ""

		directory1 = "/Ranking/bestAvgRmseCorrectListRanking.csv"
		directory2 = "/Ranking/OnlyEdges/bestAvgErrorRmseOnlyEdgesListRanking.csv"
		directory3 = "/Ranking/OnlyEdges/bestAvgRmseOnlyEdgesListRanking.csv"
		directory4 = "/Ranking/EdgeAndNonEdge/bestAvgErrorRmseListRanking.csv"
		directory5 = "/Ranking/EdgeAndNonEdge/bestAvgRmseListRanking.csv"
		directory6 = "/errorListList.csv"
		directory7 = "/errorListOnlyEdgesList.csv"

		tempList = [directory1, directory2, directory3, directory4, directory5]
		# tempList = [directory6, directory7]


		for j in tempList:
			# print(len(self.diamValues))
			self.diamValues = []
			self.rmsdValues = []
			self.avgValues = np.zeros(10)
			self.numberAtEach = np.zeros(10)
			for i in range (4, 12):
				self.createCharts("finishedSim/n" + str(i) + j, i)

			for i in range (len(self.avgValues)):
				size = len(self.diamValues)

				self.avgValues[i] = self.avgValues[i]/size

			print(j)
			print(np.array(self.avgValues))
			# print(self.numberAtEach)
			# print(len(self.diamValues))

			self.drawCharts(self.filename)

	def drawCharts(self, filename):
		#generate random set of colors to use
		colors = np.random.rand(len(self.rmsdValues))

		#plot RMSD vs diameter
		plt.ylabel('Diameter')
		plt.xlabel('RMSD')

		plt.ylim(0, 10)

		plt.scatter(self.rmsdValues, self.diamValues, c=colors)
		plt.savefig("finishedSim/" + self.filename)

		plt.close('all') 

	def createCharts(self, directory, n):
		with open(directory) as f:
		    content = f.readlines()
		content = [x.strip() for x in content] 

		#identifies name of file to write too
		if "Correct" in directory:
			self.filename = "rmseCorrect"
		elif "Error" in directory:
			self.filename = "rmseError"

			# if "errorList" not in directory:
			# 	self.filename = "rmseError"
			# else:
			# 	self.filename = "error"
		else:
			self.filename = "rmse"

		if "Only" in directory:
			self.filename+="OnlyEdge.png"
		else:
			self.filename+=".png"

		for i in range (len(content)):
			#if at even spot in content we are looking at edge name (not RMSD value)
			if i%2 == 0:
				splitLine = content[i].split(":")[0].split(" ")
				initialCondFile = "initialCond_" + splitLine[4] + splitLine[2] + "_" + splitLine[3][-1]

				initialCondDirectory = "finishedSim/n" + str(n) + "/" + splitLine[3] + "/" + initialCondFile + "/" + initialCondFile + ".csv"

				#reads in and cleans initial condition file
				with open(initialCondDirectory) as f:
					init = f.readlines()
				init = [x.strip() for x in init] 
				init = [x.replace(",", "") for x in init]

				#gets diameter of observed graph from initialCond file
				diam = int(init[init.index("Graph Diameter:") + 1])

				self.numberAtEach[diam-1]+=1

				#adds diameter value to end of list
				self.diamValues.append(diam)
			else:
				#if at odd spot in content just add float RMSD value to end of list
				self.rmsdValues.append(float(content[i]))

				self.avgValues[self.diamValues[-1]-1]+=float(content[i]) 

if __name__ == '__main__':
    aggregateCharts()
