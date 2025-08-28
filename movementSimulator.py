import matplotlib.pyplot as plt
from wallFollower import wall_follower
from mazeDataset import maze as mz
from mazeGenerator import draw_maze

robot = {"x":3, "y":0, "dir":0}

path = wall_follower(mz, robot, goal=(0,3))


def draw_movement(maze, path):
    size = len(maze)
    draw_maze(maze)
    if(path):
        px = [p[0]+0.5 for p in path]
        py = [size-p[1]-0.5 for p in path]
        plt.plot(px, py, 'ro-')  # lingkaran merah dengan garis
        



draw_movement(mz, path)
plt.show()