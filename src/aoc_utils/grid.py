import pickle
from typing import List

# A grid class where the upper left hand corner of the grid is (0,0)
# x goes up to the right, y goes up as you go down

class Grid:
    def __init__(self,max_x=None,max_y=None,_grid=None):
        if max_x != None and max_y!= None:
            self.grid = [[' ' for _ in range(max_x)] for _ in range(max_y)]
        elif _grid != None:
            self.grid = _grid
        else:
            raise ValueError(f"Inputs missing: {max_x} / {max_y} or {_grid}")

    def __eq__(self,other):
        if other == None:
            return False
        ym = len(self.grid)
        xm = len(self.grid[0])
        for y in range(ym):
            for x in range(xm):
                if self.grid[y][x] != other.grid[y][x]:
                    return False
        return True

    def __hash__(self):
        immut = tuple( tuple(inner) for inner in self.grid)
        return hash(immut)

    def get(self,x,y):
        return self.grid[y][x]
    
    def set(self,x,y,pt):
        self.grid[y][x] = pt

    def x(self):
        return(len(self.grid[0]))
    
    def y(self):
        return(len(self.grid))

    def copy(self):
        return self.pickle_copy()

    def find(self,val):
        results = []
        for y in range(self.y()):
            for x in range(self.x()):
                if self.grid[y][x] == val:
                    results.append((x,y))
        return results

    def count(self,val):
        result = 0
        for y in range(self.x()):
            for x in range(self.y()):
                if self.grid[y][x] == val:
                    result +=1
        return result

    def first(self,val):
        for y in range(self.x()):
            for x in range(self.y()):
                if self.grid[y][x] == val:
                    return (x,y)
        return (-1,-1)

    
    def pickle_copy(self):
        _ng = pickle.loads(pickle.dumps(self.grid))
        return Grid(_grid=_ng)

    def print(self):
        for y in range(self.y()):
            for x in range(self.x()):
                print( self.grid[y][x], end="" ) 
            print(' ')
        print(' ')


    @staticmethod
    def from_lines(lines: List[str]) -> "Grid":
        grid = Grid(max_x=len(lines[0]), max_y=len(lines))

        for y in range(len(lines)):
            r = lines[y]
            if len(r.strip())>0:
                for x in range(len(r)):
                    grid.set(x,y,r[x])
        return grid

