def BFS(graph, start):
    visited = []
    queue = [start]

    while queue:
        current = queue[0]
        queue = queue[1:]

        if current not in visited:
            visited.append(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return visited


def DFS(graph, start):
    visited = []

    def explore(node):
        if node not in visited:
            visited.append(node)
            for neighbor in graph[node]:
                explore(neighbor)

    explore(start)
    return visited


def selectionSort(arr):
    arr_copy = arr[:]
    sorted_list = []

    while arr_copy:
        smallest = arr_copy[0]

        for num in arr_copy:
            if num < smallest:
                smallest = num

        sorted_list.append(smallest)
        arr_copy.remove(smallest)

    return sorted_list


def bubbleSort(arr):
    n = len(arr)
    result = arr[:]

    for i in range(n):
        swapped = False

        for j in range(0, n - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


if __name__ == "__main__":
    graph = {
        0: [1, 2],
        1: [0, 3, 4],
        2: [0, 4],
        3: [1],
        4: [1, 2]
    }

    print("BFS:", BFS(graph, 0))
    print("DFS:", DFS(graph, 0))

    A = [64, 25, 12, 22, 11]
    print("Selection:", selectionSort(A))

    B = [64, 34, 25, 12, 22, 11, 90]
    print("Bubble:", bubbleSort(B))
