from bs4 import BeautifulSoup as soup
import sys
import math
from numpy import zeros
from numpy import savetxt

class persGraph:
	def __init__(self, inputFileName): 
		print("Start Parsing...")
		self.inputFileName = inputFileName

		# get graphml file
		infile = open(self.inputFileName ,"r")
		contents = infile.read()

		file = open("initialCond.csv", "w")

		# call it in beautifulSoup
		self.page_soup = soup(contents,'xml')

		self.nodes_dict = {}
		self.table = []
		self.xTable = []
		self.yTable = []

		self.initialX = []
		self.initialY = []

		self.node_count = 0

		# print(self.getNodes())
		self.getNodes()

		# rows, cols = (len(L), len(L)) 
		# endWeights = [[0 for i in range(cols)] for j in range(rows)]
		self.getEdges()

		print(self.initialX)
		print(self.initialY)
		print(self.xTable)
		print(self.yTable)
		print(self.table)

		#write initial x-coord conditions
		file.write("initialX: \n")

		for i in self.initialX:
			file.write(str(i) + ",")
		file.write("\n")

		#write initial y-coord conditions
		file.write("initialY: \n")

		for i in self.initialY:
			file.write(str(i) + ",")
		file.write("\n")

		#write initial x distances
		file.write("initial x distances: \n")

		for i in range (len(self.xTable)):
			for j in range (len(self.xTable)):
				file.write(str(self.xTable[i][j]) + ",")
			file.write("\n")
		file.write("\n")

		#write initial y distances
		file.write("initial y distances: \n")

		for i in range (len(self.yTable)):
			for j in range (len(self.yTable)):
				file.write(str(self.yTable[i][j]) + ",")
			file.write("\n")
		file.write("\n")

		#write initial distances
		file.write("initial distances: \n")

		for i in range (len(self.table)):
			for j in range (len(self.table)):
				file.write(str(self.table[i][j]) + ",")
			file.write("\n")
		file.write("\n")

		file.close()
		print("Complete parsing")


	def getNodes(self):
		# get all nodes
		nodes = self.page_soup.graphml.findAll('node')
		if(nodes != None):
			for node in nodes:
				self.node_count = len(nodes)
				# x_coord, y_coord, id 
				node_id = node['id']
				node_data = node.findAll("data")[0].findAll("y:ShapeNode")[0]
				label = node_data.findAll("y:NodeLabel")[0].text 
				if label.replace(" ", "") == "": print("empty: " + label)
				x = str(int(float(node_data.findAll("y:Geometry")[0]['x'])))
				y = str(int(float(node_data.findAll("y:Geometry")[0]['y'])))

				#store values in the node dictionary
				self.nodes_dict[node_id] = [x,y]
		else:
			print("No nodes in the file")

	def getEdges(self):
		self.table = zeros((len(self.nodes_dict), len(self.nodes_dict)), dtype=float)
		self.xTable = zeros((len(self.nodes_dict), len(self.nodes_dict)), dtype=float)
		self.yTable = zeros((len(self.nodes_dict), len(self.nodes_dict)), dtype=float)

		self.initialX = zeros(len(self.nodes_dict))
		self.initialY = zeros(len(self.nodes_dict))

		# get all edges
		edges = self.page_soup.graphml.findAll("edge")
		if edges != None:
			for edge in edges:
				# id, source, target
				edge_id = edge['id']
				source = edge['source']
				target = edge['target']

				#calculate distance
				source_xy = self.nodes_dict[source]
				target_xy = self.nodes_dict[target]

				self.initialX[self.getIndex(source)] = float(source_xy[0]) / 250
				self.initialY[self.getIndex(source)] = float(source_xy[1]) / 250

				self.initialX[self.getIndex(target)] = float(target_xy[0]) / 250
				self.initialY[self.getIndex(target)] = float(target_xy[1]) / 250 

				self.xTable[self.getIndex(source)][self.getIndex(target)] = (float(source_xy[0]) - float(target_xy[0])) / 250
				self.yTable[self.getIndex(source)][self.getIndex(target)] = (float(source_xy[1]) - float(target_xy[1])) / 250
				distance = self.distance(source_xy, target_xy)

				self.table[self.getIndex(source)][self.getIndex(target)] = distance / 250
		else:
			print("No edges in the file")

	def distance(self, source_xy, target_xy):
		x_dist = int(math.pow((int(source_xy[0]) - int(target_xy[0])), 2))
		y_dist = int(math.pow((int(source_xy[1]) - int(target_xy[1])), 2))
		distance = round(math.sqrt(x_dist+y_dist), 2)
		return distance

	def getIndex(self, node_id):
		return int(node_id[1:])

if __name__ == '__main__':
	persGraph(sys.argv[1])