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

        if successorGameState.isWin():
            return float("inf")
        if successorGameState.isLose():
            return float("-inf")

        score = successorGameState.getScore()

        if action == Directions.STOP:
            score -= 10

        foodList = newFood.asList()
        if foodList:
            closestFoodDistance = min(manhattanDistance(newPos, food) for food in foodList)
            score += 10.0 / closestFoodDistance
            score -= 4 * len(foodList)

        activeGhostDistances = []
        for ghostState, scaredTime in zip(newGhostStates, newScaredTimes):
            ghostDistance = manhattanDistance(newPos, ghostState.getPosition())
            if scaredTime > 0:
                score += 200 if ghostDistance == 0 else 8.0 / ghostDistance
            else:
                activeGhostDistances.append(ghostDistance)
                if ghostDistance == 0:
                    return float("-inf")
                if ghostDistance <= 1:
                    score -= 500
                elif ghostDistance <= 2:
                    score -= 80
                else:
                    score -= 2.0 / ghostDistance

        capsules = successorGameState.getCapsules()
        if capsules:
            closestCapsuleDistance = min(manhattanDistance(newPos, capsule) for capsule in capsules)
            score -= 20 * len(capsules)
            if activeGhostDistances and min(activeGhostDistances) <= 3:
                score += 15.0 / closestCapsuleDistance

        return score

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
        def nextAgentAndDepth(agentIndex, depth):
            nextAgent = agentIndex + 1
            if nextAgent == gameState.getNumAgents():
                return 0, depth + 1
            return nextAgent, depth

        def value(state, agentIndex, depth):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent, nextDepth = nextAgentAndDepth(agentIndex, depth)
            successorValues = [
                value(state.generateSuccessor(agentIndex, action), nextAgent, nextDepth)
                for action in legalActions
            ]

            if agentIndex == 0:
                return max(successorValues)
            return min(successorValues)

        legalActions = gameState.getLegalActions(0)
        bestAction = None
        bestValue = float("-inf")

        nextAgent, nextDepth = nextAgentAndDepth(0, 0)
        for action in legalActions:
            successor = gameState.generateSuccessor(0, action)
            actionValue = value(successor, nextAgent, nextDepth)
            if bestAction is None or actionValue > bestValue:
                bestValue = actionValue
                bestAction = action

        return bestAction

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        def nextAgentAndDepth(agentIndex, depth):
            nextAgent = agentIndex + 1
            if nextAgent == gameState.getNumAgents():
                return 0, depth + 1
            return nextAgent, depth

        def value(state, agentIndex, depth, alpha, beta):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent, nextDepth = nextAgentAndDepth(agentIndex, depth)

            if agentIndex == 0:
                maxValue = float("-inf")
                for action in legalActions:
                    successor = state.generateSuccessor(agentIndex, action)
                    maxValue = max(maxValue, value(successor, nextAgent, nextDepth, alpha, beta))
                    if maxValue > beta:
                        return maxValue
                    alpha = max(alpha, maxValue)
                return maxValue

            minValue = float("inf")
            for action in legalActions:
                successor = state.generateSuccessor(agentIndex, action)
                minValue = min(minValue, value(successor, nextAgent, nextDepth, alpha, beta))
                if minValue < alpha:
                    return minValue
                beta = min(beta, minValue)
            return minValue

        legalActions = gameState.getLegalActions(0)
        bestAction = None
        bestValue = float("-inf")
        alpha = float("-inf")
        beta = float("inf")

        nextAgent, nextDepth = nextAgentAndDepth(0, 0)
        for action in legalActions:
            successor = gameState.generateSuccessor(0, action)
            actionValue = value(successor, nextAgent, nextDepth, alpha, beta)
            if bestAction is None or actionValue > bestValue:
                bestValue = actionValue
                bestAction = action
            alpha = max(alpha, bestValue)

        return bestAction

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
        def nextAgentAndDepth(agentIndex, depth):
            nextAgent = agentIndex + 1
            if nextAgent == gameState.getNumAgents():
                return 0, depth + 1
            return nextAgent, depth

        def value(state, agentIndex, depth):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent, nextDepth = nextAgentAndDepth(agentIndex, depth)
            successorValues = [
                value(state.generateSuccessor(agentIndex, action), nextAgent, nextDepth)
                for action in legalActions
            ]

            if agentIndex == 0:
                return max(successorValues)
            return sum(successorValues) / len(successorValues)

        legalActions = gameState.getLegalActions(0)
        bestAction = None
        bestValue = float("-inf")

        nextAgent, nextDepth = nextAgentAndDepth(0, 0)
        for action in legalActions:
            successor = gameState.generateSuccessor(0, action)
            actionValue = value(successor, nextAgent, nextDepth)
            if bestAction is None or actionValue > bestValue:
                bestValue = actionValue
                bestAction = action

        return bestAction

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: Combines the game score with food, capsule, and ghost
    distance features. It rewards clearing food and chasing scared ghosts,
    while heavily penalizing states that are too close to active ghosts.
    """
    if currentGameState.isWin():
        return float("inf")
    if currentGameState.isLose():
        return float("-inf")

    pacmanPosition = currentGameState.getPacmanPosition()
    foodList = currentGameState.getFood().asList()
    ghostStates = currentGameState.getGhostStates()
    capsules = currentGameState.getCapsules()

    score = currentGameState.getScore()

    if foodList:
        foodDistances = [manhattanDistance(pacmanPosition, food) for food in foodList]
        closestFoodDistance = min(foodDistances)
        score += 20.0 / (closestFoodDistance + 1)
        score -= 3 * len(foodList)

    activeGhostDistances = []
    for ghostState in ghostStates:
        ghostDistance = manhattanDistance(pacmanPosition, ghostState.getPosition())
        scaredTime = ghostState.scaredTimer

        if scaredTime > 0:
            if ghostDistance == 0:
                score += 500
            elif ghostDistance <= scaredTime:
                score += 60.0 / ghostDistance
            else:
                score += 5.0 / ghostDistance
        else:
            activeGhostDistances.append(ghostDistance)
            if ghostDistance == 0:
                return float("-inf")
            if ghostDistance <= 1:
                score -= 1000
            elif ghostDistance <= 2:
                score -= 350
            elif ghostDistance <= 3:
                score -= 120
            elif ghostDistance <= 4:
                score -= 40
            else:
                score -= 4.0 / ghostDistance

    if capsules:
        capsuleDistances = [manhattanDistance(pacmanPosition, capsule) for capsule in capsules]
        closestCapsuleDistance = min(capsuleDistances)
        score -= 25 * len(capsules)
        if activeGhostDistances and min(activeGhostDistances) <= 5:
            score += 80.0 / (closestCapsuleDistance + 1)

    return score

# Abbreviation
better = betterEvaluationFunction
