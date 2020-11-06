pip3 install networkx

mkdir n$1

for counter in {1..6}
do
	python graphyGraph.py $1

	if [[ $counter -gt 3 ]]
	then
		python nonRandomSimulations.py $1
		python createInitialConditions.py $1 $counter "1"
		randomOrNotFilename="polygon"$counter
	else
		python generate3randompoints.py $1
		python createInitialConditions.py $1 $counter "0"
		randomOrNotFilename="rand"$counter
	fi

	mkdir $randomOrNotFilename
	count=0
	while read p; do
	  thirdString=""
	  filename="${p/.csv/$thirdString}"
	  mkdir $filename
	  # echo "$p"
	  python "convertToYed.py" $1 $p
	  python "robotarium_python_simulator/lf.py" $1 $p
	  python "robotarium_python_simulator/moveTogether.py" $1 $p
	  python "robotarium_python_simulator/finalCorrectPos.py" $1 $p

	  mv $p "${p/.csv/$thirdString}"
	  mv correctPos.csv $filename
	  mv lfPos.csv $filename
	  mv togetherPos.csv $filename
	  mv distances.csv $filename

	  secondString=".graphml"
	  mv "${p/.csv/$secondString}" $filename

	  mv $filename $randomOrNotFilename

	  let "count+=1"
	done < Filenames$counter.txt
	mv $randomOrNotFilename n$1
	mv Filenames$counter.txt n$1
done

mv "n"$1".txt" n$1
mv edges.csv n$1
