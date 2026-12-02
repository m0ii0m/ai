# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
#
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"
        for g in newGhostStates:
            if g.scaredTimer > 0:
                continue
            if manhattanDistance(newPos, g.getPosition()) <= 1:
                return -float('inf')

        newFoodList = newFood.asList()
        if not newFoodList:
            return successorGameState.getScore()

        return successorGameState.getScore() + 1 / min(manhattanDistance(newPos, f) for f in newFoodList)

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"
        actions = gameState.getLegalActions(0)
        nextAgent = 1 % gameState.getNumAgents()
        nextDepth = 1 if nextAgent == 0 else 0

        maxi = -float('inf')
        action = None
        for a in actions:
            v = self.minimax(gameState.generateSuccessor(0, a), nextAgent, nextDepth)
            if v > maxi:
                maxi = v
                action = a

        return action

    def minimax(self, state, agentIndex, depth):
        if state.isWin() or state.isLose() or depth >= self.depth:
            return self.evaluationFunction(state)

        nextAgent = (agentIndex + 1) % state.getNumAgents()
        nextDepth = depth + 1 if nextAgent == 0 else depth

        actions = state.getLegalActions(agentIndex)
        if not actions:
            return self.evaluationFunction(state)

        if agentIndex == 0:
            return max(self.minimax(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth) for a in actions)
        else:
            return min(self.minimax(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth) for a in actions)


class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        actions = gameState.getLegalActions(0)
        nextAgent = 1 % gameState.getNumAgents()
        nextDepth = 1 if nextAgent == 0 else 0

        maxi = -float('inf')
        action = None
        alpha = -float('inf')
        beta = float('inf')
        for a in actions:
            v = self.alphabeta(gameState.generateSuccessor(0, a), nextAgent, nextDepth, alpha, beta)
            if v > maxi:
                maxi = v
                action = a
                alpha = max(alpha, v)

        return action

    def alphabeta(self, state, agentIndex, depth, alpha, beta):
        if state.isWin() or state.isLose() or depth >= self.depth:
            return self.evaluationFunction(state)

        nextAgent = (agentIndex + 1) % state.getNumAgents()
        nextDepth = depth + 1 if nextAgent == 0 else depth

        actions = state.getLegalActions(agentIndex)
        if not actions:
            return self.evaluationFunction(state)

        if agentIndex == 0:
            v = -float('inf')
            for a in actions:
                v = max(v, self.alphabeta(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth, alpha, beta))
                if v > beta:
                    return v
                alpha = max(alpha, v)
            return v
        else:
            v = float('inf')
            for a in actions:
                v = min(v, self.alphabeta(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth, alpha, beta))
                if v < alpha:
                    return v
                beta = min(beta, v)
            return v

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        actions = gameState.getLegalActions(0)
        nextAgent = 1 % gameState.getNumAgents()
        nextDepth = 1 if nextAgent == 0 else 0

        values = [self.expectimax(gameState.generateSuccessor(0, a), nextAgent, nextDepth) for a in actions]
        v = max(values)
        newActions = []
        for i in range(len(values)):
            if values[i] == v:
                newActions.append(actions[i])

        return random.choice(newActions)

    def expectimax(self, state, agentIndex, depth):
        if state.isWin() or state.isLose() or depth >= self.depth:
            return self.evaluationFunction(state)

        nextAgent = (agentIndex + 1) % state.getNumAgents()
        nextDepth = depth + 1 if nextAgent == 0 else depth

        actions = state.getLegalActions(agentIndex)
        if not actions:
            return self.evaluationFunction(state)

        if agentIndex == 0:
            return max(self.expectimax(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth) for a in actions)
        else:
            return sum(self.expectimax(state.generateSuccessor(agentIndex, a), nextAgent, nextDepth) for a in actions) /  len(actions)

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: Game score, plus the reciprocal of the distance to the closest
        food, minus a penalty per remaining capsule and for dangerous ghosts
        within one step, plus a bonus for reachable scared ghosts.
    """
    "*** YOUR CODE HERE ***"
    pos = currentGameState.getPacmanPosition()
    food = currentGameState.getFood()
    ghostStates = currentGameState.getGhostStates()
    capsules = currentGameState.getCapsules()

    total = currentGameState.getScore()

    foodList = food.asList()
    if foodList:
        total += 1 / min(manhattanDistance(pos, f) for f in foodList)

    total -= len(capsules) * 25

    for g in ghostStates:
        dist = manhattanDistance(pos, g.getPosition())
        if g.scaredTimer == 0:
            if dist <= 1:
                total -= 200
        elif g.scaredTimer > dist:
            total += 50 / max(dist, 1)


    return total

# Abbreviation
better = betterEvaluationFunction
