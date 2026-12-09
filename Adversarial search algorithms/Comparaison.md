## Speed: Minimax vs Alpha-Beta

time python pacman.py -p MinimaxAgent   -l smallClassic -a depth=2 -n 3 -q -f
time python pacman.py -p AlphaBetaAgent -l smallClassic -a depth=2 -n 3 -q -f

time python pacman.py -p MinimaxAgent   -l minimaxClassic -a depth=4 -n 5 -q -f
time python pacman.py -p AlphaBetaAgent -l minimaxClassic -a depth=4 -n 5 -q -f


## Worst case vs average: trapped Pacman

python pacman.py -p MinimaxAgent    -l trappedClassic -a depth=3 -n 10 -q
python pacman.py -p AlphaBetaAgent  -l trappedClassic -a depth=3 -n 10 -q
python pacman.py -p ExpectimaxAgent -l trappedClassic -a depth=3 -n 10 -q


## Random ghosts vs chasing ghosts

python pacman.py -p AlphaBetaAgent  -l smallClassic -a depth=2 -n 10 -q
python pacman.py -p ExpectimaxAgent -l smallClassic -a depth=2 -n 10 -q

python pacman.py -p AlphaBetaAgent  -l smallClassic -a depth=2 -n 10 -q -g DirectionalGhost
python pacman.py -p ExpectimaxAgent -l smallClassic -a depth=2 -n 10 -q -g DirectionalGhost


## Score-only vs better evaluation function

python pacman.py -p AlphaBetaAgent  -l smallClassic -a depth=2,evalFn=better -n 10 -q
python pacman.py -p ExpectimaxAgent -l smallClassic -a depth=2,evalFn=better -n 10 -q
