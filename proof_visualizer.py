from pyvis.network import Network
import networkx as nx


def build_graph_from_inferences(inferences):
    # inferences: lista de {'conclusion':..., 'justification':{'rule':..., 'premises':[...], 'theta':...}}
    g = Network(directed=True)
    for inf in inferences:
        c = inf['conclusion']
        g.add_node(c, label=c)
        for p in inf['justification'].get('premises', []):
            g.add_node(p, label=p)
            g.add_edge(c, p)
    return g


def save_html_graph(net: Network, path='proof.html'):
    net.show(path)