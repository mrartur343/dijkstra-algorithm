# Написання алгоритму дейкстра
# 1. функція отримує словник з ребер графу (індекс - точка 1. значення - (точка 2, вага)
# 2. маємо отримати всі найкоротші відстані та шляхи до кожної точки з 1 точки
import typing


def dijkstra(graph: typing.List[typing.Dict[int, float]], start: int):
    finded =[start]
    current = start

    weight_matrix = [float("inf") for _ in range(len(graph))]
    weight_matrix[start] = 0


    while len(finded)<len(graph):

        for i, paths in enumerate(graph):
            if i not in finded and i in graph[current] and weight_matrix[current]+graph[current][i]<weight_matrix[i]:
                weight_matrix[i] = weight_matrix[current]+graph[current][i]

        print(current, end='')
        print(weight_matrix)

        m_index = 0
        m_weight = float('inf')

        i = 0
        for w in weight_matrix:
            if w<m_weight and i not in finded:
                m_weight = w
                m_index = i
            i+=1

        current = m_index
        finded.append(current)

if __name__ == '__main__':
    dijkstra(graph=[
        {1: 5, 2: 10, 5: 2},
        {0: 5, 2: 2, 3: 4},
        {0: 10, 1: 2, 3: 7, 4: 10},
        {1: 4, 2: 7, 5: 3},
        {2: 10},
        {0: 2, 3: 3}
        ], start=0)

