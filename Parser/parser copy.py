##NOTE: THIS FILE SHOULD NOT BE USED (Parser.py FILE IN FOLDER SHOULD BE USED)
##NOTE: THIS IS JUST FOR COMMENTS FOR FUTURE UNDERSTANDING OF CODE

from bs4 import BeautifulSoup as soup
import sys
import math
from numpy import zeros
from numpy import savetxt

class Parser:
	def __init__(self, inputFileName): 
		print("Start Parsing...")
		self.inputFileName = inputFileName #takes in filename from command line 

		# get graphml file
		infile = open(self.inputFileName ,"r") #opens the file specified
		contents = infile.read() #reads the graph in the specified file 

		# call it in beautifulSoup
		self.page_soup = soup(contents,'xml') #get the data from the xml file (sets up xml parser)

		self.nodes_dict = {}
		self.table = []

		self.getNodes() #gets all nodes from graph read in
		self.getEdges() #gets all edges from graph read in

		print("Complete parsing")

	def getNodes(self):
		#csv file for nodes
		nodesFileName = self.inputFileName.replace(".graphml", "") + "_nodes.csv" #sets up filename for nodes file
		nodesFile = open(nodesFileName, "w") #opens the node file for writing
		headers = "id,label,x,y\n" 
		nodesFile.write(headers) #writes labels declared above into nodes file

		# get all nodes
		nodes = self.page_soup.graphml.findAll('node') #gets all nodes from xml parser (self.page_soup)
		if(nodes != None): #make sure there are > 0 nodes
			for node in nodes:
				# x_coord, y_coord, id 
				node_id = node['id'] #gets id of the node being looked at
				node_data = node.findAll("data")[0].findAll("y:ShapeNode")[0] #retrieves all data associated with current node
				label = node_data.findAll("y:NodeLabel")[0].text #retrieves label of current node
				if label.replace(" ", "") == "": print("empty: " + label) #checks to see if label is empty
				x = str(int(float(node_data.findAll("y:Geometry")[0]['x']))) #retrieves x coord of node being observed
				y = str(int(float(node_data.findAll("y:Geometry")[0]['y']))) #retrieves y coord of node being observed

				#store values in the node dictionary
				self.nodes_dict[node_id] = [x,y]

				nodesFile.write(node_id + "," + label + "," + x + "," + y + "\n") #writes all node information to node file
				print("id " + node_id + ",label " + label + ",x " + x + ",y " + y) #prints node information to terminal
		else:
			print("No nodes in the file")

		nodesFile.close() 

	# add distance
	def getEdges(self):
		#csv file for esges
		edgesFileName = self.inputFileName.replace(".graphml", "") + "_edges.csv" #set up edges file
		edgesFile = open(edgesFileName, "w") #open edge file for writing
		headers = "id,source,target,distance\n"
		edgesFile.write(headers) #write headers declared above to edge file
		self.table = zeros((len(self.nodes_dict), len(self.nodes_dict)), dtype=float) #instantiate table to be size of nodes dictionary

		# get all edges
		edges = self.page_soup.graphml.findAll("edge") #finds all edges in xml parser
		if edges != None: #check to make sure there are edges in the file
			for edge in edges:
				# id, source, target
				edge_id = edge['id'] #get id of current edge
				source = edge['source'] #get source node of current edge
				target = edge['target'] #get sink node of current edge

				#calculate distance
				source_xy = self.nodes_dict[source] #get xy coord of source
				target_xy = self.nodes_dict[target] #get xy coord of sink
				distance = self.distance(source_xy, target_xy) #calculate distance from source to sink

				self.table[self.getIndex(source)][self.getIndex(target)] = distance #fill correct indeces with distance info (in edge table)

				edgesFile.write(edge_id + "," + source + "," + target + "," + str(distance) + "\n") #write edge information in file 
				print("id " + edge_id + ",source " + source + ",target " + target + ", distance " + str(distance)) #print edge information to terminal
		else:
			print("No edges in the file")

		# write out matrix
		# since we are graphing directed graph, row represents from and column represents to
		matrixFileName = self.inputFileName.replace(".graphml", "") + "_matrix.csv" #sets up matrix filename
		matrixFile = open(matrixFileName, "w") #open matrix file to write
		savetxt(matrixFileName, self.table, fmt='%.2f') #saves table into matrix file
		matrixFile.close()

		edgesFile.close()

	# return the distance between two points
	def distance(self, source_xy, target_xy):
		x_dist = int(math.pow((int(source_xy[0]) - int(target_xy[0])), 2)) #diff of x coords
		y_dist = int(math.pow((int(source_xy[1]) - int(target_xy[1])), 2)) #diff of y coords
		distance = round(math.sqrt(x_dist+y_dist), 2) #calculate distance
		return distance

	def getIndex(self, node_id):
		return int(node_id[1:]) #get index where specific node is located



if __name__ == '__main__':
    Parser(sys.argv[1])
