from model.model import Model

myModel = Model()
myModel.getAllAirports()
myModel.buildGraph(5)

nodes, edges = myModel.getGraphDetails()
print(len(nodes), len(edges))

bestPath , bestValue = myModel.handleBestPAth(270, 224, 4)
print(bestValue)
for node in bestPath:
    print(node)