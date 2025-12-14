from dijkstra import Graph


def main():
    graph = {
        "A": {"B": 3, "C": 3},
        "B": {"A": 3, "D": 3.5, "E": 2.8},
        "C": {"A": 3, "E": 2.8, "F": 3.5},
        "D": {"B": 3.5, "E": 3.1, "G": 10},
        "E": {"B": 2.8, "C": 2.8, "D": 3.1, "G": 7},
        "F": {"C": 3.5, "G": 2.5},
        "G": {"D": 10, "E": 7, "F": 2.5},
    }
    G = Graph(graph)
    distances = G.shortest_distances("B")
    to_F = distances["F"]
    print(f"The shortest distance from B to F is {to_F}")


if __name__ == "__main__":
    main()
