
from collections import defaultdict
from src.graph_basics import DirectedLabelledGraph


class IndexedDirectedGraph(DirectedLabelledGraph):
    """Directed labelled graph with a subject index."""

    def __init__(self):
        super().__init__()

        self.subject_index = defaultdict(set)

    def add_edge(self, subject, predicate, object_):

        super().add_edge(subject, predicate, object_)

        self.subject_index[subject].add(
            (predicate, object_)
        )

    def get_neighbors(self, node):

        return {
            object_
            for predicate, object_
            in self.subject_index.get(node, set())
        }

    def get_outgoing_edges(self, node):

        return self.subject_index.get(
            node, set()
        ).copy()
if __name__ == "__main__":

    graph = IndexedDirectedGraph()

    graph.add_edge(
        "Panadol", "hasIngredient", "Paracetamol"
    )

    graph.add_edge(
        "Panadol", "hasForm", "Tablet"
    )

    graph.add_edge(
        "Ibuprofen", "hasForm", "Tablet"
    )

    print("Index:", dict(graph.subject_index))

    print("Neighbors:",
          graph.get_neighbors("Panadol"))

    print("Outgoing edges:",
          graph.get_outgoing_edges("Panadol"))