import robotMovement as mv
from mazeDataset import maze as mz

robot ={ "x":0, "y":0, "dir":1}

def wall_follower(maze, robot, goal=(3,3)):
    path = [(robot["x"], robot["y"])]
    size = len(maze)
    steps = 0

    while (robot["x"], robot["y"]) != goal and steps < 100:
        cell = maze[robot["y"]][robot["x"]]

        # arah kiri relatif
        left_dir = (robot["dir"] - 1) % 4
        front_dir = robot["dir"]
        right_dir = (robot["dir"] + 1) % 4

        if not mv.has_wall(cell, left_dir):
            mv.turn_left(robot)
            mv.move_forward(robot)
        elif not mv.has_wall(cell, front_dir):
            mv.move_forward(robot)
        elif not mv.has_wall(cell, right_dir):
            mv.turn_right(robot)
            mv.move_forward(robot)
        else:
            mv.turn_back(robot)
            mv.move_forward(robot)

        path.append((robot["x"], robot["y"]))
        steps += 1

    return path

path= wall_follower(mz, robot)
print(f"path = {path}")