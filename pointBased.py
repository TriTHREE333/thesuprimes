import math
import matplotlib.pyplot as plot


class point():
    def __init__(self, x, y, z):
        self.pathsFound = False
        self.QuickestPath = []
        self.bestCost = math.inf
        self.x = x
        self.y = y
        self.z = z

    def GetInterPointDistance(self, nextPoint): #uses 3d pythagoras to get distances between points
        deltaX = self.x - nextPoint.x
        deltaY = self.y - nextPoint.y
        deltaZ = self.z - nextPoint.z
        dist1Sq = (deltaX**2)+(deltaY**2)
        dist2 = math.sqrt((deltaZ**2)+(dist1Sq))
        print(self, nextPoint, dist2)
        return dist2

def calculatePointPathTime(pointPath: list[point]):
    totalDist = 0
    try:
        previousPoint = pointPath[0]
        for nextPoint in pointPath:
            if(nextPoint != previousPoint):
                totalDist += previousPoint.GetInterPointDistance(nextPoint)
            previousPoint = nextPoint
    except IndexError:
        pass
    return totalDist

class Slice(): #multiple points in the same x axis, basically a group
    def __init__(self, ConeRadius, ConeHeight, x, maxY, maxZ, points: int): #auto creates points using a maxY, maxZ value
        self.points = []
        self.x = x;
        for i in range(0, points):
            t = i / (points - 1) if points > 1 else 0.0
            pointZ = maxZ * t
            radAtZ = max(0.0, ConeRadius * (1.0 - pointZ / ConeHeight)) if ConeHeight > 0 else 0.0
            pointY = math.sqrt(max(0.0, radAtZ**2 - (x - ConeRadius) ** 2))
            self.points.append(point(x, pointY, pointZ))

    def printPoints(self): #debug stuff
        pointCoords = []
        for myPoint in self.points:
            pointCoords.append([myPoint.x, myPoint.y, myPoint.z])
        print(pointCoords)

    def findPointPath(self, index: int, checkRange: int, nextSlicesListOriginal: list["Slice"]):
            if not self.points:
                return []

            currentPoint = self.points[index]

            if currentPoint.pathsFound:
                return currentPoint.QuickestPath

            if not nextSlicesListOriginal:
                return [currentPoint]

            nextSlice = nextSlicesListOriginal[0]
            remainingSlices = nextSlicesListOriginal[1:]

            if not nextSlice.points:
                return [currentPoint]

            k = max(1, min(checkRange, len(nextSlice.points)))
            closestPoints = sorted(
                nextSlice.points,
                key=lambda p: currentPoint.GetInterPointDistance(p)
            )[:k]

            paths = []
            for candPt in closestPoints:
                candIdx = nextSlice.points.index(candPt)
                subPath = nextSlice.findPointPath(candIdx, checkRange, remainingSlices)
                if subPath:
                    paths.append([currentPoint] + subPath)

            if not paths:
                return [currentPoint]

            bestPath = []
            bestTime = math.inf
            for path in paths:
                time = calculatePointPathTime(path)
                if time < bestTime:
                    bestPath = path
                    bestTime = time

            currentPoint.QuickestPath = bestPath
            currentPoint.bestCost = bestTime
            currentPoint.pathsFound = True

            return bestPath
                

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
            newSlice = Slice(radius, height, sliceX, maxY, maxZ, pointCount)
            self.slices.append(newSlice)
        startSlice = Slice(radius, height, 0, 0, 0, 1)
        self.slices.insert(0, startSlice)
        endSlice = Slice(radius, height, radius*2, 0, 0, 1)
        self.slices.append(endSlice)

    def CleanSlices(self):
        for mySlice in self.slices:
            if(mySlice.points.__len__() <= 0):
                self.slices.remove(mySlice)

    def printSlices(self):
        for mySlice in self.slices:
            mySlice.printPoints();

    def countPoints(self):
        pointCount = 0
        for mySlice in self.slices:
            pointCount += len(mySlice.points)
        return pointCount

    def showSlicePointCounts(self):
        pointCounter = []
        for mySlice in self.slices:
            pointCounter.append(mySlice.points.__len__())
        return pointCounter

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

    def getPathPointLists(self, path):
        x = []
        y = []
        z = []
        for pnt in path:
            x.append(pnt.x)
            y.append(pnt.y)
            z.append(pnt.z)
        returnList = [x, y, z]
        return returnList

    def findConePaths(self):
        return self.slices[0].findPointPath(0, 2, self.slices[1:])
           

def main():
    #point1 = point(2,3,4)
    #point2 = point(3,4,5)
    #print(point1.GetInterPointDistance(point2))
    #slice1 = Slice(2, 450, 600, 10)
    #slice1.printPoints()
    resolution = float(input("Enter resolution \nRecommended 50 to 150\n"))
    slices = int(resolution)
    coneRadius = float(input("Enter cone radius \nRecommended 962\n"))
    coneHeight = math.sqrt((1000**2)-(coneRadius**2))
    slicePointDist = coneRadius/resolution
    cone1 = Cone(coneHeight, coneRadius, slices, slicePointDist)
    cone1.CleanSlices()

    fig = plot.figure()
    figPlot = fig.add_subplot(projection = "3d")
    pointCoordLists = cone1.getPointLists()
    figPlot.scatter(pointCoordLists[0], pointCoordLists[1], pointCoordLists[2], c="blue", marker = ".", s = 1)
    figPlot.set_aspect('equal')
    plot.show()

    print(cone1.showSlicePointCounts())
    print("Finding Cone Paths")
    fig = plot.figure()
    figPlot = fig.add_subplot(projection = "3d")
    quickestPath = cone1.findConePaths()
    pointCoordListsQuickest = cone1.getPathPointLists(quickestPath)
    figPlot.scatter(pointCoordListsQuickest[0], pointCoordListsQuickest[1], pointCoordListsQuickest[2], c="red", marker = ".", s = 2)
    figPlot.scatter(pointCoordLists[0], pointCoordLists[1], pointCoordLists[2], c="blue", marker = ".", s = 1)
    figPlot.set_aspect('equal')
    plot.show()

    #cone1.printSlices()
    #print(cone1.countPoints())


if __name__ == "__main__":
    main()