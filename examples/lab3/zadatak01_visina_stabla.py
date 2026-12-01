import queue


def visina_stabla(graph, start):
    queue_paths = queue.Queue()
    queue_paths.put([start])
    visina = 0
    while not queue_paths.empty():
        path = queue_paths.get()
        visina = len(path)
        for dest in graph[path[-1]]:
            if dest not in path:
                queue_paths.put(path + [dest])
    return visina


if __name__ == "__main__":
    graf = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F", "G"],
        "D": ["H"],
        "E": ["G", "I"],
        "F": ["J"],
        "G": ["J"],
        "H": [],
        "I": ["J"],
        "J": [],
    }
    print(visina_stabla(graf, "A"))

    neusmeren = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F", "G"],
        "D": ["B", "H"],
        "E": ["B", "G", "I"],
        "F": ["C", "J"],
        "G": ["C", "E", "J"],
        "H": ["D"],
        "I": ["E", "J"],
        "J": ["F", "G", "I"],
    }
    print(visina_stabla(neusmeren, "A"))
