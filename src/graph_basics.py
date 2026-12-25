
class DirectedLabelledGraph:
    """A basic directed, edge-labelled graph."""

    def __init__(self):
        self.nodes = set()
        self.relations = set()
        self.triples = set()

    def add_node(self, node):
        """Add a vertex to the graph."""
        self.nodes.add(node)

    def add_edge(self, subject, predicate, object_):
        """Add a directed, labelled edge."""

        self.nodes.add(subject)
        self.nodes.add(object_)
        self.relations.add(predicate)

        self.triples.add(
            (subject, predicate, object_)
        )

    def get_neighbors(self, node):
        """Return outgoing neighboring nodes."""

        return {
            object_
            for subject, predicate, object_
            in self.triples
            if subject == node
        }

    def get_triples(self):
        """Return a copy of the graph triples."""
        return self.triples.copy()

    def __len__(self):
        """Return the number of unique triples."""
        return len(self.triples)

if __name__ == "__main__":

    graph = DirectedLabelledGraph()

    graph.add_edge(
        "Panadol", "hasIngredient", "Paracetamol"
    )

    graph.add_edge(
        "Panadol", "hasForm", "Tablet"
    )

    # Intentionally add a duplicate triple.
    graph.add_edge(
        "Panadol", "hasIngredient", "Paracetamol"
    )

    # Add an isolated node.
    graph.add_node("Ibuprofen")

    print("Nodes:", graph.nodes)
    print("Relations:", graph.relations)
    print("Triples:", graph.get_triples())
    print("Neighbors:", graph.get_neighbors("Panadol"))
    print("Number of triples:", len(graph))