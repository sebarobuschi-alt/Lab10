from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._filiali = []
    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        for f in DAO.read_all_filiali():
            self._filiali.append(f)
            self.G.add_node((f.id,f.nome,f.provincia))
        for b in DAO.get_collegamenti(threshold):
            u = (b["id_o"], b["nome_o"], b["pro_o"])
            v = (b["id_a"], b["nome_a"], b["pro_a"])
            self.G.add_edge(u, v,weight=b["importo_medio"])
        return self.G




    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        self._edges = self.G.edges
        return len(self._edges)

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        self._nodes = self.G.nodes
        return len(self._nodes)


    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        tuple_edges = []
        for u, v, data in self.G.edges(data=True):
            tuple_edges.append(((u[1],u[2]), (v[1],v[2]), data.get("weight", None)))
        return tuple_edges