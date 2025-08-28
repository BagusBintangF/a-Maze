# mask N=0 E=1 S=2 W=3

dx = [0, 1, 0, -1]
dy = [-1, 0, 1, 0]

def has_wall(cell, direction):
    mask = [1,2,4,8]
    return (cell & mask[direction]) != 0

def turn_left(robot):
    robot["dir"] = (robot["dir"] - 1) % 4

def turn_right(robot):
    robot["dir"] = (robot["dir"] +1 ) % 4

def turn_back(robot):
    robot["dir"] = (robot["dir"] + 2) % 4

def move_forward(robot):
    robot["x"] += dx[robot["dir"]]
    robot["y"] += dy[robot["dir"]]
