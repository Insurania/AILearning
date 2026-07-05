# search.py
# ---------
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

# 文件说明：
# 这个文件是 Project 1 最核心的算法文件，需要你在这里实现通用搜索算法。
# 这些算法会被 searchAgents.py 中的 Pacman agent 调用，用来在迷宫中找路径。
#
# 主要类/函数：
# - SearchProblem: 搜索问题抽象接口，定义起点、目标测试、后继状态和路径代价。
# - tinyMazeSearch: 官方给的小迷宫硬编码示例，只适用于 tinyMaze。
# - depthFirstSearch: 深度优先搜索 DFS，需要你实现。
# - breadthFirstSearch: 广度优先搜索 BFS，需要你实现。
# - uniformCostSearch: 一致代价搜索 UCS，需要你实现。
# - nullHeuristic: 始终返回 0 的启发函数，供 A* 默认使用。
# - aStarSearch: A* 搜索，需要结合路径代价和启发函数实现。

"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    frontier = util.Stack()
    visited = set()

    # 栈里保存两个东西：
    # state 是当前所在状态；actions 是从起点走到 state 的动作列表。
    frontier.push((problem.getStartState(), []))

    while not frontier.isEmpty():
        state, actions = frontier.pop()

        # 如果这个状态已经展开过，就不要重复搜索，避免在图里绕圈。
        if state in visited:
            continue

        visited.add(state)

        # 找到目标时，返回从起点到目标的动作序列。
        if problem.isGoalState(state):
            return actions

        # getSuccessors 会给出所有合法后继：
        # successor 是下一个状态，action 是走到那里要执行的动作，
        # stepCost 是这一步的代价；DFS 本身不需要用 stepCost。
        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                frontier.push((successor, actions + [action]))

    # 正常测试里一般不会走到这里；如果没有路径，就返回空动作列表。
    return []

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    frontier = util.Queue()
    visited = set()

    # BFS 使用队列保存待探索节点。
    # 队列里同样保存二元组：
    # state 是当前状态；actions 是从起点走到 state 的动作列表。
    frontier.push((problem.getStartState(), []))

    while not frontier.isEmpty():
        state, actions = frontier.pop()

        # 已经展开过的状态不用重复处理，否则容易在图里绕圈。
        if state in visited:
            continue

        visited.add(state)

        # BFS 第一次到达目标时，动作数就是最少的。
        if problem.isGoalState(state):
            return actions

        # 按 getSuccessors 给出的合法后继顺序入队。
        # successor 是下一个状态，action 是走到它的动作，
        # stepCost 对普通 BFS 不重要，因为 BFS 默认每一步代价相同。
        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                frontier.push((successor, actions + [action]))

    return []

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    
    frontier = util.PriorityQueue()
    visited = set()

    frontier.push((problem.getStartState(), [], 0), 0)

    while not frontier.isEmpty():
        state, actions, totalCost = frontier.pop()

        if state in visited:
            continue

        visited.add(state)

        if problem.isGoalState(state):
            return actions
        
        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                newActions = actions + [action]
                newCost = totalCost + stepCost
                frontier.push((successor, newActions, newCost), newCost)

    return []

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    frontier = util.PriorityQueue()
    visited = set()

    startState = problem.getStartState()
    frontier.push((startState, [], 0), heuristic(startState, problem))

    while not frontier.isEmpty():
        state, actions, totalCost = frontier.pop()

        if state in visited:
            continue

        visited.add(state)

        if problem.isGoalState(state):
            return actions
        
        for successor, action, stepCost in problem.getSuccessors(state):
            if successor not in visited:
                newActions = actions + [action]
                newCost = totalCost + stepCost
                frontier.push((successor, newActions, newCost), newCost + heuristic(successor, problem))

    return []


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
