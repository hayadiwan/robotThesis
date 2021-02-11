#!/bin/bash

# pip3 install networkx
# pip3 install matplotlib
# pip3 install numpy
# pip3 install cvxopt
# pip3 install pyyed
# pip3 install scipy

#creates folder for n value (i.e. if you call ./robotThesis.sh 4 then all files are stored in n4)
#only argument of robotThesis.sh is number of vertices
mkdir n$1

#increase for loop upper bound to 6 if you want polygon simulations
for counter in {1..3}
do
	# #generates all acyclic persistent non-iso graphs on n= vertices
	python3 graphGenerator.py $1

	#identifies if this is a random/polygon simulation and generates corresponding initial (x, y) coordinates
	#also creates initial conditions for each directed graph
	if [[ $counter -gt 3 ]]
	then
		python3 nonRandomSimulations.py $1
		python3 createInitialConditions.py $1 $counter "1"
		randomOrNotFilename="polygon"$counter
	else
		python3 generateRandStartingPoints.py $1
		python3 createInitialConditions.py $1 $counter "0"
		randomOrNotFilename="rand"$counter
	fi

	mkdir $randomOrNotFilename

	#goes through al directed graphs under each of the point sets (i.e. rand1, rand2 are point sets)
	while read p; do
	  emptyString=""
	  filename="${p/.csv/$emptyString}"

	  #makes folder location for specific directed graph
	  mkdir $filename

	  #created yEd representation of graph
	  python3 "convertToYed.py" $1 $p

	  #runs leader follower on current graph
	  python3 "robotarium_python_simulator/lf.py" $1 $p $2 0

	  #if moveTogether.py completes it will write "done" in done.txt
	  #if this doesn't happen run it again (basically run moveTogether.py on this graph until it completes)
	 #  touch done.txt
	 #  while [ ! -s done.txt ]; do
		# echo $p
		# python3 "robotarium_python_simulator/moveTogether.py" $1 $p
	 #  done
	 #  rm done.txt

	  #calculate correct positions at each iteration
	  python3 "robotarium_python_simulator/correctPos.py" $1 $p

	  cutString="_"$(echo $p | cut -d'_' -f 3)

	  #prints all collected data to file
	  python3 "printErrorResults.py" distances.csv correctPos.csv $p $1 $cutString $randomOrNotFilename

	  #moves all files into initialCond file for each directed graph
	  mv $p $filename
	  mv correctPos.csv $filename
	  mv lfPos.csv $filename
	  # mv togetherPos.csv $filename
	  mv distances.csv $filename
	  secondString=".graphml"
	  mv "${p/.csv/$secondString}" $filename
	  mv $filename $randomOrNotFilename
	done < Filenames$counter.txt

	index=1

	#moves all error/data files into _graph# folder
	while read f; do 
		cutString=_graph$index

		mkdir $cutString

		mv rmseCorrect$cutString.csv $cutString
		mv averageDist$cutString.csv $cutString
		mv errorDist$cutString.csv $cutString
		mv rmseDist$cutString.csv $cutString
		mv $cutString $randomOrNotFilename

		let "index+=1"
	done < n$1.txt

	#moves folder of data above into n# folder
	mv $randomOrNotFilename n$1

	#moves filenames of all directed graph under this point set into n# folder
	mv Filenames$counter.txt n$1
done

#moves files that list undirected/directed graphs under this n value into n# folder
mv "n"$1".txt" n$1
mv edges.csv n$1

#runs error comparison script and diameter script
# touch finishedRoute.txt
sh ./fixDiameter.sh $1 $2
sh ./resultCompilation.sh $1

mv n$1 finishedSim
mv finishedRoute.txt finishedSim/n$1

sh ./newResultComp.sh $1
