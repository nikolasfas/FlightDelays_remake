import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._idMapA = {}
        self._graph = nx.Graph()

    def handleBestPAth(self, source_id, destination_id, t):

        self._bestPath = []
        self._bestValue = 0

        source = self._idMapA[source_id]
        destination = self._idMapA[destination_id]

        parziale = [source]
        self._ricorsione(parziale, destination, t, 0)
        return self._bestPath, self._bestValue


    def _ricorsione(self, parziale, destination, t, currentValue):
        print(parziale)

        if len(parziale) == t+1:
            if parziale[-1] == destination:
                if currentValue > self._bestValue:
                    self._bestValue = currentValue
                    self._bestPath = copy.deepcopy(parziale)

        if len(parziale) < t+1:
            for node in self._graph.neighbors(parziale[-1]):

                if node not in parziale:

                    newValue = self._graph[parziale[-1]][node]["weight"]
                    parziale.append(node)
                    self._ricorsione(parziale, destination, t, currentValue + newValue)
                    parziale.pop()



    def handleAeroportiConnessi(self, source_id):

        source = self._idMapA[int(source_id)]

        viciniT = []
        neighbors = self._graph.neighbors(source)

        for node in neighbors:
            viciniT.append((node, self._graph[source][node]["weight"]))

        viciniT.sort(key=lambda x: x[1], reverse=True)
        return viciniT



    def getAllAirports(self):
        airports = DAO.getAllAirports()
        for airport in airports:
            self._idMapA[airport.ID] = airport

    def buildGraph(self, N):

        airportsNodes = DAO.getAllNodes(N, self._idMapA)

        self._graph.add_nodes_from(airportsNodes)

        links = DAO.getAlLEdges()

        for link in links:
            a1 = self._idMapA[link[0]]
            a2 = self._idMapA[link[1]]

            if a1 in self._graph.nodes and a2 in self._graph.nodes:
                peso = int(link[2])

                self._graph.add_edge(a1, a2, weight=peso)

    def getGraphDetails(self):
        nodes = self._graph.nodes
        edges=  self._graph.edges
        return nodes, edges
