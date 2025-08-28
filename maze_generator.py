import matplotlib.pyplot as plt
from maze_dataset import maze as mz

robot = {"x":0, "y":0, "dir":"E"}

mask = [1,2,4,8]
def draw_maze(maze):
    print(maze)
    size = len(maze)
    print(f"size : {size}")
    for y in range(size):
        print(f"y : {y}")
        for x in range(size):
            print(f"x : {x}")
            cell = maze[y][x]
            print(cell)
            if cell & mask[0] : plt.plot([x, x+1], [size-y, size-y], 'k-')
            if cell & mask[2] : plt.plot([x, x+1], [size-y-1, size-y-1], 'k-')
            if cell & mask[3]: plt.plot([x, x], [size-y-1, size-y], 'k-')
            if cell & mask[1] : plt.plot([x+1, x+1], [size-y-1, size-y], 'k-')

    plt.gca().set_aspect('equal')
    plt.plot(robot["x"]+0.5, size-robot["y"]-0.5, "ro")
    plt.show()

draw_maze(mz)