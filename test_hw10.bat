cls

echo off
echo Beginning Graphing tests > capture.txt
echo Beginning Graphing tests
echo. >> capture.txt
python test_graphing_functions.py >> capture.txt 2>&1
echo Graphing tests complete.

echo. >> capture.txt
echo. >> capture.txt
echo Beginning Project_10_graphs evaluation >> capture.txt
echo Beginning Project_10_graphs evaluation
jupyter nbconvert --to notebook --execute Project_10_graphs.ipynb
echo >> Project_10_graphs evaluation complete. >> capture.txt
echo >> Project_10_graphs evaluation complete.

echo. >> capture.txt
echo. >> capture.txt
echo Beginning image comparison >> capture.txt
echo Beginning image comparison
echo. >> capture.txt
jupyter nbconvert "Project_10_graphs.nbconvert.ipynb" --to pdf >> capture.txt 2>&1
echo >> Image comparison complete. >> capture.txt
echo Image comparison complete.

echo. >> capture.txt
echo. >> capture.txt
echo *********************** All Tests Complete *********************** >> capture.txt

echo on