class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def print_list(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))

    def reverse(self):
        prev_node = None
        current_node = self.head
        while current_node:
            next_node = current_node.next
            current_node.next = prev_node 
            
            prev_node = current_node
            current_node = next_node
        
        self.head = prev_node

    def merge_sort(self):
        if not self.head or not self.head.next:
            return self.head

        self.head = self._merge_sort_recursive(self.head)

    def _get_middle(self, head):
        if not head:
            return head

        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow

    def _merge_sort_recursive(self, head):
        if not head or not head.next:
            return head

        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left_half = self._merge_sort_recursive(head)
        right_half = self._merge_sort_recursive(next_to_middle)

        sorted_list_head = self._merge_sorted_nodes(left_half, right_half)
        return sorted_list_head

    def _merge_sorted_nodes(self, left_head, right_head):
        if not left_head:
            return right_head
        if not right_head:
            return left_head

        if left_head.data <= right_head.data:
            result_head = left_head
            left_head = left_head.next
        else:
            result_head = right_head
            right_head = right_head.next
        
        current = result_head

        while left_head and right_head:
            if left_head.data <= right_head.data:
                current.next = left_head
                left_head = left_head.next
            else:
                current.next = right_head
                right_head = right_head.next
            current = current.next

        if left_head:
            current.next = left_head
        elif right_head:
            current.next = right_head
            
        return result_head

def merge_two_sorted_lists(list1: LinkedList, list2: LinkedList) -> LinkedList:
    merged_list = LinkedList()

    merged_list.head = merged_list._merge_sorted_nodes(list1.head, list2.head)
    return merged_list


if __name__ == "__main__":
    # --- 1. Реверсування списку ---
    print("--- 1. Реверсування списку ---")
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.append(4)

    print("Початковий список:")
    ll.print_list()

    ll.reverse()
    print("Реверсований список:")
    ll.print_list()
    print("-" * 20)

    # --- 2. Сортування списку ---
    print("\n--- 2. Сортування списку ---")
    ll_sort = LinkedList()
    ll_sort.append(4)
    ll_sort.append(2)
    ll_sort.append(1)
    ll_sort.append(5)
    ll_sort.append(3)

    print("Несортований список:")
    ll_sort.print_list()

    ll_sort.merge_sort()
    print("Відсортований список:")
    ll_sort.print_list()
    print("-" * 20)

    # --- 3. Об'єднання двох відсортованих списків ---
    print("\n--- 3. Об'єднання двох відсортованих списків ---")
    ll1 = LinkedList()
    ll1.append(5)
    ll1.append(10)
    ll1.append(15)

    ll2 = LinkedList()
    ll2.append(2)
    ll2.append(3)
    ll2.append(20)

    print("Список 1:")
    ll1.print_list()
    print("Список 2:")
    ll2.print_list()

    merged_ll = merge_two_sorted_lists(ll1, ll2)
    print("Об'єднаний відсортований список:")
    merged_ll.print_list()
    print("-" * 20)
