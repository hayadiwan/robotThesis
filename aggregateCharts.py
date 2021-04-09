import matplotlib.pyplot as plt
import numpy as np
import sys

class aggregateCharts:
	def __init__(self):
		self.filename = ""

		directory1 = "/Ranking/bestAvgRmseCorrectListRanking.csv"
		directory2 = "/Ranking/OnlyEdges/bestAvgErrorRmseOnlyEdgesListRanking.csv"
		directory3 = "/Ranking/OnlyEdges/bestAvgRmseOnlyEdgesListRanking.csv"
		directory4 = "/Ranking/EdgeAndNonEdge/bestAvgErrorRmseListRanking.csv"
		directory5 = "/Ranking/EdgeAndNonEdge/bestAvgRmseListRanking.csv"
		directory6 = "/errorListList.csv"
		directory7 = "/errorListOnlyEdgesList.csv"

		tempList = [directory1, directory2, directory3, directory4, directory5, directory6, directory7]
		file = open("aggregateData.csv", "w")
		self.numberAtEach = np.zeros(9)
		self.totalTable = np.zeros([9, 7], dtype = float)

		index = 0
		#go through each of the data files
		for j in tempList:
			upperBound = 8
			self.diamValues = []
			self.rmsdValues = []
			self.avgValues = np.zeros(9)
			self.numberAtEach = np.zeros(9)

			#goes through values of n=4 --> n=upperBound
			for i in range (4, upperBound):
				#collects data to be drawn on charts
				self.createCharts("finishedSim/n" + str(i) + j, i)

			#averages all average lists/tables
			for i in range (len(self.avgValues)):
				if self.avgValues[i] != 0:
					self.avgValues[i] = self.avgValues[i]/self.numberAtEach[i]
				self.totalTable[i][index] = self.avgValues[i]

			#draws charts from data collected in createCharts
			self.drawCharts(self.filename)

			#write values to file
			file.write(j + "\n")

			for k in range (len(self.avgValues)):
				file.write(str(self.avgValues[k]) + "\n")
			file.write("\n")

			index+=1


		#write data to file
		file.write("TOTAL VALID ACROSS ALL N:\n")
		for i in range (len(self.numberAtEach)):
			file.write(str(self.numberAtEach[i]) + "\n")
		file.write("\n")

		file.write("TOTAL TABLE:\n")
		for i in range(9):
			tempString = ""
			for j in range(7):
				tempString+=(str(self.totalTable[i][j]) + ",")
			file.write(tempString + "\n")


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
			if "percentError" in directory:
				self.filename = "percentError"
			else:
				self.filename = "rmseError"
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
