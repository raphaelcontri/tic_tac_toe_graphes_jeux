class graph_d :
    """ classe graph_d. La fonction ajouter_noeud est mal nommée, il s'agirait plus d'ue méthode ajouter_arrête """
    
    def __init__(self) :
        self.adj = dict()

    def ajouter_sommet(self, x) :
        self.adj[x] = set()

    def ajouter_noeud(self, u, v) :
        self.adj[u].add(v)

    def __str__(self) :
        res = str()
        for e in self.adj :
            res += str(e) + " : " + str(self.adj[e]) + "\n"
        return res

    def dicodegres(self) :
        res = dict()
        for e in self.adj :
            res[e] = len(self.adj[e])
        return res
    def voisins(self, s) :
        return list(self.adj[s]) ## liste comme ça on peut parcourir les voisins, ce qui arrive fréquemment dans les algos
