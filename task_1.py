from collections import deque

node_mapping = {
    "Термінал 1": 0, "Термінал 2": 1,
    "Склад 1": 2,    "Склад 2": 3,    "Склад 3": 4,    "Склад 4": 5,
    "Магазин 1": 6,  "Магазин 2": 7,  "Магазин 3": 8,  "Магазин 4": 9,
    "Магазин 5": 10, "Магазин 6": 11, "Магазин 7": 12, "Магазин 8": 13,
    "Магазин 9": 14, "Магазин 10": 15, "Магазин 11": 16, "Магазин 12": 17,
    "Магазин 13": 18, "Магазин 14": 19,
    "Супер-Джерело": 20, "Супер-Споживач": 21
}
INF = float('inf')  # Нескінченна пропускна здатність
raw_data = [
    ("Супер-Джерело", "Термінал 1", INF),
    ("Супер-Джерело", "Термінал 2", INF),
    
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 3", 15),
    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),
    ("Склад 1", "Магазин 1", 15),
    ("Склад 1", "Магазин 2", 10),
    ("Склад 1", "Магазин 3", 20),
    ("Склад 2", "Магазин 4", 15),
    ("Склад 2", "Магазин 5", 10),
    ("Склад 2", "Магазин 6", 25),
    ("Склад 3", "Магазин 7", 20),
    ("Склад 3", "Магазин 8", 15),
    ("Склад 3", "Магазин 9", 10),
    ("Склад 4", "Магазин 10", 20),
    ("Склад 4", "Магазин 11", 10),
    ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),
    ("Склад 4", "Магазин 14", 10),
    
    ("Магазин 1", "Супер-Споживач", INF),
    ("Магазин 2", "Супер-Споживач", INF),
    ("Магазин 3", "Супер-Споживач", INF),
    ("Магазин 4", "Супер-Споживач", INF),
    ("Магазин 5", "Супер-Споживач", INF),
    ("Магазин 6", "Супер-Споживач", INF),
    ("Магазин 7", "Супер-Споживач", INF),
    ("Магазин 8", "Супер-Споживач", INF),
    ("Магазин 9", "Супер-Споживач", INF),
    ("Магазин 10", "Супер-Споживач", INF),
    ("Магазин 11", "Супер-Споживач", INF),
    ("Магазин 12", "Супер-Споживач", INF),
    ("Магазин 13", "Супер-Споживач", INF),
    ("Магазин 14", "Супер-Споживач", INF)
    
]

def create_capacity_matrix(node_mapping, raw_data):


    N = len(node_mapping)
    capacity_matrix = [[0] * N for _ in range(N)]

    for from_node, to_node, capacity in raw_data:
        i = node_mapping[from_node]
        j = node_mapping[to_node]
        capacity_matrix[i][j] = capacity

    return capacity_matrix



# function for BFS
def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    
    
    queue = deque([source])
    visited[source] = True
    

    while queue:
        
        current_node = queue.popleft()
       

        for neighbor in range(len(capacity_matrix)):
            # check if the neighbor is not visited and there is available capacity
            if (
                not visited[neighbor]
                and capacity_matrix[current_node][neighbor]
                - flow_matrix[current_node][neighbor]
                > 0
            ):
                parent[neighbor] = current_node
                
                visited[neighbor] = True
                if neighbor == sink:
                    return True
                queue.append(neighbor)
                
                

    return False


# Main function to implement Edmonds-Karp algorithm
def edmonds_karp(capacity_matrix, source, sink):
    num_nodes = len(capacity_matrix)
    flow_matrix = [
        [0] * num_nodes for _ in range(num_nodes)
    ]  # Initialize flow matrix with zeros
  
    parent = [-1] * num_nodes
    
    
    
    max_flow = 0

    # While there is a path from source to sink in the residual graph, add flow along the path found by BFS
    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        # Find the minimum capacity along the found path (bottleneck)
        path_flow = float("Inf")
        current_node = sink

        while current_node != source:
            previous_node = parent[current_node]
            
            path_flow = min(
                path_flow,
                capacity_matrix[previous_node][current_node]
                - flow_matrix[previous_node][current_node],
            )
            current_node = previous_node

        # Update the flow along the path, considering the reverse flow
        current_node = sink
        while current_node != source:
            previous_node = parent[current_node]
            
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow
            current_node = previous_node

        # Increase the overall flow by the path flow
        max_flow += path_flow

    return max_flow, flow_matrix


if __name__ == "__main__":
    reverse_node_mapping = {index: name for name, index in node_mapping.items()}

    source_name = "Супер-Джерело"
    sink_name = "Супер-Споживач"

    source = node_mapping[source_name]
    sink = node_mapping[sink_name]

    capacity_matrix = create_capacity_matrix(node_mapping, raw_data)
   
    max_flow, flow_matrix = edmonds_karp(capacity_matrix, source, sink)
   
    print(
        f"Max flow from {reverse_node_mapping[source]} ({source}) "
        f"to {reverse_node_mapping[sink]} ({sink}): {max_flow}"
    )

   
    

    print(f"{'Термінал':<15} | {'Магазин':<12} | Фактичний Потік")
    print("-" * 50)

    # Список наших терміналів та магазинів (їхні індекси в матриці)
    terminals = [0, 1]  # Термінал 1, Термінал 2
    stores = list(range(6, 20))  # Магазини 1-14


    # Словник для назв
    names = {0: "Термінал 1", 1: "Термінал 2"}
    for m in range(1, 15):
        names[m + 5] = f"Магазин {m}"

    # Перебираємо кожну пару Термінал -> Магазин
    for t in terminals:
        for m in stores:
            total_flow_t_to_m = 0.0
            
            # Шукаємо проміжні склади (індекси 2, 3, 4, 5)
            for s in range(2, 6):
                # Перевіряємо, чи йде потік через цей склад до нашого магазину
                # та чи приходив взагалі потік від нашого терміналу на цей склад
                if flow_matrix[s][m] > 0 and flow_matrix[t][s] > 0:
                    
                    # Рахуємо, скільки всього товару зайшло на цей склад з усіх терміналів
                    total_inflow_to_warehouse = sum(flow_matrix[any_t][s] for any_t in terminals)
                    
                    if total_inflow_to_warehouse > 0:
                        # Частка нашого терміналу у загальному обсязі складу
                        share = flow_matrix[t][s] / total_inflow_to_warehouse
                        # Скільки з цього пішло в конкретний магазин
                        total_flow_t_to_m += flow_matrix[s][m] * share
            
            # Якщо між ними зафіксовано потік, виводимо рядок у таблицю
            if total_flow_t_to_m > 0:
                # Округляємо до 1 знака після коми, якщо числа вийшли дробовими
                print(f"{names[t]:<15} | {names[m]:<12} | {round(total_flow_t_to_m, 1)}")
