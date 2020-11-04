#!/bin/bash
#!/usr/bin/python

#notes:
# echo "Hello World"
# old="output/old/$lib.dat"
# Use $1 to get the first argument:
# echo $1

pip3 install networkx

# python createInitialConditions.py $1
mkdir n$1

for counter in {1..3}
do
	python graphyGraph.py $1
	python generate3randompoints.py $1
	python createInitialConditions.py $1 $counter

	count=0
	while read p; do
	  mkdir $count"("$counter")"
	  # echo "$p"
	  python "robotarium_python_simulator/lf.py" $1 $p
	  python "robotarium_python_simulator/finalCorrectPos.py" $1 $p
	  mv $p $count"("$counter")"
	  mv correctPos.csv $count"("$counter")"
	  mv pos.csv $count"("$counter")"
	  mv distances.csv $count"("$counter")"

	  mv $count"("$counter")" n$1
	  mv Filenames$counter.txt n$1
	  let "count+=1"
	done < Filenames$counter.txt
done

mv edges.csv n$1

# mv initialCond.csv triangle3
# mv correct.csv triangle3
# mv pos.csv triangle3
# mv distances.csv triangle3

#take user input for file to parse and N vertices
#use user input to create folder name :)