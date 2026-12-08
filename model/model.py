import networkx as nx
from database.dao import DAO


# Classe che rappresenta una stazione ferroviaria.
# Ogni stazione è identificata dal suo id e dal suo nome.
class Stazione:

    def __init__(self, id, nome):
        self.id = id
        self.nome = nome

    # Permette di stampare direttamente il nome della stazione.
    def __str__(self):
        return self.nome



class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO

        self.G.clear()

        # Recuperiamo dal database tutte le tratte dell'anno indicato.
        tratte = DAO.get_tratte_by_year(year)

        # Dizionario per conservare le stazioni già create.
        # La chiave è l'id della stazione.
        stazioni = {}

        # Analizziamo tutte le tratte recuperate dal database.
        for t in tratte:

            id1 = t[0]
            nome1 = t[1]
            id2 = t[2]
            nome2 = t[3]

            # Se la prima stazione non è ancora stata creata,
            # creiamo il relativo oggetto.
            if id1 not in stazioni:
                stazioni[id1] = Stazione(id1, nome1)

            # Facciamo la stessa cosa per la seconda stazione.
            if id2 not in stazioni:
                stazioni[id2] = Stazione(id2, nome2)

            # Aggiungiamo un arco tra le due stazioni.
            # Se i nodi non esistono ancora, NetworkX li crea automaticamente.
            self.G.add_edge(stazioni[id1], stazioni[id2])



    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO

        componenti = list(nx.connected_components(self.G))

        return len(componenti)


    def get_reachable_bfs_tree(self, start):
        """
        Trova le stazioni raggiungibili utilizzando BFS di NetworkX.
        """

        # Costruiamo l'albero di visita BFS a partire dalla stazione scelta.
        albero = nx.bfs_tree(self.G, start)

        # Restituiamo tutti i nodi dell'albero tranne quello iniziale.
        raggiungibili = []

        for nodo in albero.nodes():
            if nodo != start:
                raggiungibili.append(nodo)

        return raggiungibili

    def get_reachable_iterative(self, start):
        """
        Trova le stazioni raggiungibili utilizzando un algoritmo iterativo.
        """

        # Lista delle stazioni già visitate.
        visitati = [start]

        # Lista delle stazioni ancora da visitare.
        da_visitare = [start]

        # Continuiamo finché ci sono stazioni da visitare.
        while len(da_visitare) > 0:

            # Estraiamo una stazione dalla lista.
            corrente = da_visitare.pop()

            # Esaminiamo tutti i suoi vicini.
            for vicino in self.G.neighbors(corrente):

                # Se il vicino non è ancora stato visitato,
                # lo aggiungiamo a entrambe le liste.
                if vicino not in visitati:
                    visitati.append(vicino)
                    da_visitare.append(vicino)

        # Eliminiamo la stazione iniziale dal risultato.
        visitati.remove(start)

        return visitati





    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO

        # Prima tecnica: utilizziamo la BFS di NetworkX.
        raggiungibili_bfs = self.get_reachable_bfs_tree(start)

        # Seconda tecnica: utilizziamo il nostro algoritmo iterativo.
        raggiungibili_iterative = self.get_reachable_iterative(start)

        # Confrontiamo i risultati delle due tecniche.
        if set(raggiungibili_bfs) == set(raggiungibili_iterative):
            print("Le due tecniche hanno prodotto lo stesso risultato.")
        else:
            print("Attenzione: i risultati delle due tecniche sono diversi.")

        # Restituiamo le stazioni raggiungibili.
        return raggiungibili_bfs
