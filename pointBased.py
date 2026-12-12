import math
import matplotlib.pyplot as plot


class point():
    x = 0;
    y = 0;
    z = 0;
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def GetInterPointDistance(self, point):
        deltaX = self.x - point.x
        deltaY = self.y - point.y
        deltaZ = self.z - point.z
        dist1Sq = (deltaX**2)+(deltaY**2)
        dist2 = math.sqrt((deltaZ**2)+(dist1Sq))
        return dist2

class Slice():
    def __init__(self, x, maxY, maxZ, points):
        self.points = []
        self.x = x;
        for i in range(0, points):
            pointY = maxY - (maxY*(i/points))
            pointZ = (maxZ*(i/points))
            newPoint = point(x, pointY, pointZ)
            self.points.append(newPoint)

    def printPoints(self):
        pointCoords = []
        for myPoint in self.points:
            pointCoords.append([myPoint.x, myPoint.y, myPoint.z])
        print(pointCoords)

class Cone():

    def __init__(self, height, radius, sliceCount, slicePointDist):
        self.slices = []
        self.radius = radius
        self.height = height
        for i in range(0, sliceCount):
            sliceX = (radius*2)*i*(1/sliceCount)
            if(sliceX <= radius):
                maxZ = height*(2*i/sliceCount)
            else:
                maxZ = height*(2 - (2*i/sliceCount))
            maxY = math.sqrt(max(0, radius**2 - (sliceX - radius)**2))
            pointCount = round(math.sqrt((maxZ**2)+(maxY**2))/slicePointDist)         
            newSlice = Slice(sliceX, maxY, maxZ, pointCount)
            self.slices.append(newSlice)
        startSlice = Slice(0, 0, 0, 1)
        self.slices.insert(0, startSlice)
        endSlice = Slice(radius*2, 0, 0, 1)
        self.slices.append(endSlice)
        

    def printSlices(self):
        for mySlice in self.slices:
            mySlice.printPoints();

    def countPoints(self):
        pointCount = 0
        for mySlice in self.slices:
            pointCount += len(mySlice.points)
        return pointCount

    def getPointLists(self):
        x = []
        y = []
        z = []
        for mySlice in self.slices:
            for myPoint in mySlice.points:
                x.append(myPoint.x)
                y.append(myPoint.y)
                z.append(myPoint.z)
        returnList = [x,y,z]
        #print(returnList)
        return (returnList)
                

def main():
    #point1 = point(2,3,4)
    #point2 = point(3,4,5)
    #print(point1.GetInterPointDistance(point2))
    #slice1 = Slice(2, 450, 600, 10)
    #slice1.printPoints()
    resolution = int(input("Enter resolution \nRecommended 50 to 150\n"))
    slices = resolution
    coneRadius = int(input("Enter cone radius \nRecommended 962\n"))
    coneHeight = math.sqrt((1000**2)-(coneRadius**2))
    slicePointDist = coneRadius/resolution
    cone1 = Cone(coneHeight, coneRadius, slices, slicePointDist)
    #cone1.printSlices()
    #print(cone1.countPoints())

    fig = plot.figure()
    figPlot = fig.add_subplot(projection = "3d")
    pointCoordLists = cone1.getPointLists()
    figPlot.scatter(pointCoordLists[0], pointCoordLists[1], pointCoordLists[2], c="blue", marker = ".", s = 1)
    figPlot.set_aspect('equal')
    plot.show()

if __name__ == "__main__":
    main()