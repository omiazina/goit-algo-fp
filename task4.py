import uuid
import heapq
from typing import List, Optional, Tuple, Dict, Any
 
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


class GraphLayoutBuilder:
    def __init__(self, root_node: Node):
        self.root = root_node
        self.graph = nx.DiGraph()
        self.pos = {self.root.id: (0, 0)}

    def _build_recursive(self, node: Node, x: float = 0, y: float = 0, layer: int = 1):
        if node is not None:
            self.graph.add_node(node.id, color=node.color, label=node.val)
            if node.left:
                self.graph.add_edge(node.id, node.left.id)
                l = x - 1 / 2 ** layer
                self.pos[node.left.id] = (l, y - 1)
                self._build_recursive(node.left, x=l, y=y - 1, layer=layer + 1)
            if node.right:
                self.graph.add_edge(node.id, node.right.id)
                r = x + 1 / 2 ** layer
                self.pos[node.right.id] = (r, y - 1)
                self._build_recursive(node.right, x=r, y=y - 1, layer=layer + 1)

    def build(self) -> Tuple[nx.DiGraph, Dict]:
        self._build_recursive(self.root)
        return self.graph, self.pos


class TreeVisualizer:
    def __init__(self, graph: nx.DiGraph, pos: Dict):
        self.graph = graph
        self.pos = pos

    def draw(self):
        colors = [node[1]['color'] for node in self.graph.nodes(data=True)]
        labels = {node[0]: node[1]['label'] for node in self.graph.nodes(data=True)}
        plt.figure(figsize=(8, 5))
        nx.draw(self.graph, pos=self.pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
        plt.show()


class HeapTreeBuilder:
    @staticmethod
    def _build_recursive(heap_array: List[Any], index: int = 0) -> Optional[Node]:
        if index < len(heap_array):
            node = Node(heap_array[index])
            left_index = 2 * index + 1
            right_index = 2 * index + 2
            node.left = HeapTreeBuilder._build_recursive(heap_array, left_index)
            node.right = HeapTreeBuilder._build_recursive(heap_array, right_index)
            return node
        return None

    @staticmethod
    def build_from_array(heap_array: List[Any]) -> Optional[Node]:
        return HeapTreeBuilder._build_recursive(heap_array)


if __name__ == '__main__':
    raw_array = [100, 19, 36, 17, 3, 25, 1, 2, 7]
    heapq.heapify(raw_array)
    
    # 1. Побудова дерева з купи
    heap_root = HeapTreeBuilder.build_from_array(raw_array)
    
    # 2. Побудова графа та позицій для візуалізації
    graph_builder = GraphLayoutBuilder(heap_root)
    graph, pos = graph_builder.build()
    
    # 3. Візуалізація графа
    visualizer = TreeVisualizer(graph, pos)
    visualizer.draw()
