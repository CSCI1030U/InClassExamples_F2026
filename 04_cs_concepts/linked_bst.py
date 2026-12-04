class LinkedBST:
    class Node:
        def __init__(self, value):
            self.value = value 
            self.left = None 
            self.right = None 
    
    def __init__(self):
        self.root = None 
    
    def insert(self, value):
        self.root = self._insert(self.root, value)
    
    def _insert(self, node, value):
        if node is None:
            return LinkedBST.Node(value)
        
        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value >= node.value:
            node.right = self._insert(node.right, value)

        return node

    def contains(self, value):
        node = self.root 
        while node is not None:
            if value == node.value:
                return True 
            elif value < node.value:
                node = node.left 
            else: # value > node.value 
                node = node.right 
        return False 
    
    def in_order(self):
        results = []
        self._in_order(self.root, results)
        return results 
    
    def _in_order(self, node, results):
        if node is None:
            return 
        
        self._in_order(node.left, results)
        results.append(node.value)
        self._in_order(node.right, results)
    
    def print(self):
        self._print(self.root, 0)
    
    def _print(self, node, depth):
        if node is None:
            return 
        
        self._print(node.right, depth + 1)
        print('\t' * depth + str(node.value))
        self._print(node.left, depth + 1)


tree = LinkedBST()
tree.insert(8)
tree.insert(6)
tree.insert(10)
tree.insert(1)
tree.insert(-1)
tree.insert(11)
tree.insert(23)
tree.insert(9)
tree.print()
print(f'{tree.contains(8) = }')
print(f'{tree.contains(6) = }')
print(f'{tree.contains(10) = }')
print(f'{tree.contains(-1) = }')
print(f'{tree.contains(23) = }')
print(f'{tree.contains(4) = }')
print(f'{tree.in_order() = }')