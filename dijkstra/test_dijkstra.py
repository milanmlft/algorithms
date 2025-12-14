import pytest

from dijkstra import Graph


@pytest.fixture()
def the_graph() -> Graph:
    return Graph(
        {
            "A": {"B": 3, "C": 3},
            "B": {"A": 3, "D": 3.5, "E": 2.8},
            "C": {"A": 3, "E": 2.8, "F": 3.5},
            "D": {"B": 3.5, "E": 3.1, "G": 10},
            "E": {"B": 2.8, "C": 2.8, "D": 3.1, "G": 7},
            "F": {"C": 3.5, "G": 2.5},
            "G": {"D": 10, "E": 7, "F": 2.5},
        }
    )


def test_graph_add_edge(the_graph: Graph):
    # Update existing edge
    the_graph.add_edge("A", "B", 100)
    assert the_graph.graph["A"]["B"] == 100

    # Add new edge
    the_graph.add_edge("X", "Y", 99)
    assert the_graph.graph["X"]["Y"] == 99


def test_shortest_distance(the_graph: Graph):
    from_A = the_graph.shortest_distances("A")
    assert from_A["B"] == 3

    from_B = the_graph.shortest_distances("B")
    assert from_B["F"] == 9.1
    assert from_B["C"] == 5.6
    assert from_B["B"] == 0


def test_shortest_path(the_graph: Graph):
    assert the_graph.shortest_path("B", "F") == ["B", "E", "C", "F"]
    assert the_graph.shortest_path("B", "B") == ["B"]
    assert the_graph.shortest_path("A", "G") == ["A", "C", "F", "G"]
