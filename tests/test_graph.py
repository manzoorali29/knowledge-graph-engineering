from src.graph_basics import DirectedLabelledGraph
from src.indexed_graph import IndexedDirectedGraph


class TestDirectedLabelledGraph:

    def test_add_node(self):
        graph = DirectedLabelledGraph()
        graph.add_node("Panadol")

        assert "Panadol" in graph.nodes

    def test_add_edge(self):
        graph = DirectedLabelledGraph()
        graph.add_edge("A", "relation", "B")

        assert ("A", "relation", "B") in graph.triples

    def test_duplicate_triples(self):
        graph = DirectedLabelledGraph()

        graph.add_edge("A", "relation", "B")
        graph.add_edge("A", "relation", "B")

        assert len(graph) == 1

    def test_neighbors(self):
        graph = DirectedLabelledGraph()

        graph.add_edge("A", "r1", "B")
        graph.add_edge("A", "r2", "C")

        assert graph.get_neighbors("A") == {"B", "C"}

    def test_isolated_node(self):
        graph = DirectedLabelledGraph()
        graph.add_node("A")

        assert graph.get_neighbors("A") == set()


class TestIndexedDirectedGraph:

    def test_index_consistency(self):
        graph = IndexedDirectedGraph()
        graph.add_edge("A", "r1", "B")

        assert ("r1", "B") in graph.subject_index["A"]

    def test_indexed_neighbors(self):
        graph = IndexedDirectedGraph()

        graph.add_edge("A", "r1", "B")
        graph.add_edge("A", "r2", "C")

        assert graph.get_neighbors("A") == {"B", "C"}

    def test_unknown_node(self):
        graph = IndexedDirectedGraph()

        assert graph.get_neighbors("Unknown") == set()