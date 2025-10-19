import heapq
from typing import List, Dict
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt

from task4 import Node, GraphLayoutBuilder, HeapTreeBuilder


def generate_color_gradient(start_hex, end_hex, n):
    s_r, s_g, s_b = int(start_hex[1:3], 16), int(start_hex[3:5], 16), int(start_hex[5:7], 16)
    e_r, e_g, e_b = int(end_hex[1:3], 16), int(end_hex[3:5], 16), int(end_hex[5:7], 16)
    
    return [
        f'#{int(s_r + (e_r - s_r) * i / (n - 1)):02x}'
        f'{int(s_g + (e_g - s_g) * i / (n - 1)):02x}'
        f'{int(s_b + (e_b - s_b) * i / (n - 1)):02x}'
        for i in range(n)
    ]

def dfs_iterative(root: Node) -> List[Node]:
    if not root:
        return []
    visited_order = []
    stack = [root]
    while stack:
        node = stack.pop()
        visited_order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return visited_order

def bfs_iterative(root: Node) -> List[Node]:
    if not root:
        return []
    visited_order = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        visited_order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return visited_order

def visualize_traversal(traversal_name: str, traversal_order: List[Node], graph: nx.DiGraph, pos: Dict):
    num_nodes = len(traversal_order)
    colors = generate_color_gradient("#00008B", "#ADD8E6", num_nodes)
    
    plt.figure(figsize=(10, 7))
    plt.title(f"Візуалізація обходу: {traversal_name}")

    for i, node in enumerate(traversal_order):
        graph.nodes[node.id]['color'] = colors[i]
        
        node_colors = [n[1]['color'] for n in graph.nodes(data=True)]
        labels = {n[0]: n[1]['label'] for n in graph.nodes(data=True)}
        
        plt.clf()
        plt.title(f"Візуалізація обходу: {traversal_name} (крок {i+1})")
        nx.draw(graph, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=node_colors)
        plt.pause(0.5)

    plt.show()

if __name__ == '__main__':
    raw_array = [100, 19, 36, 17, 3, 25, 1, 2, 7]
    heapq.heapify(raw_array)
    
    # 1. Побудова дерева з купи
    heap_root = HeapTreeBuilder.build_from_array(raw_array)
    
    # 2. Побудова графа та позицій для візуалізації
    graph_builder = GraphLayoutBuilder(heap_root)
    graph, pos = graph_builder.build()

    # 3. Візуалізація обходу в глибину (DFS)
    dfs_order = dfs_iterative(heap_root)
    visualize_traversal("DFS", dfs_order, graph, pos)

    # Скидаємо кольори до початкових для наступної візуалізації
    for node in dfs_order:
        graph.nodes[node.id]['color'] = "skyblue"

    # 4. Візуалізація обходу в ширину (BFS)
    bfs_order = bfs_iterative(heap_root)
    visualize_traversal("BFS", bfs_order, graph, pos)
