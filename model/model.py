from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._dict_nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        if self._nodes is None:
            self._nodes = DAO.get_filiale()
        if self._edges is None:
            self._edges = DAO.get_bonifici()
        if self._dict_nodes is None:
            self._dict_nodes = {}
            for el in self._nodes:
                self._dict_nodes[el.id] = el

        for n in self._nodes:
            self.G.add_node(n)

        for e in self._edges:
            u = self._dict_nodes[e.id_filiale_origine]
            v = self._dict_nodes[e.id_filiale_destinazione]
            if self.G.has_edge(u, v):
                self.G[u][v]['totale'] += e.importo
                self.G[v][u]['n'] += 1
            else:
                self.G.add_edge(u, v, totale=e.importo, n = 1)

        for u,v in list(self.G.edges()):
            media = self.G[u][v]['totale'] / self.G[u][v]['n']
            if media < threshold:
                self.G.remove_edge(u, v)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))
