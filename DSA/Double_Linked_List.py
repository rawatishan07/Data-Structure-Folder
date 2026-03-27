class Node:
    def __init__(self, data):
        self.data = data    # Data stored in the node
        self.next = None    # Pointer to next node  
        self.prev = None    # Pointer to previous node 

    def insert_at_head(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node            # First node becomes head
        else:
            new_node.next = self.head       # New node points to current head
            self.head.prev = new_node       # Current head's prev points to new node
            self.head = new_node            # Update head to new node

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:             # Find the last node
                current = current.next
            current.next = new_node         # Connect last node to new node
            new_node.prev = current         # Connect new node back to last node
    
    def insert_at(self, data, position):
        new_node = Node(data)
        if position == 0:
            self.insert_at_head(data)
            return
        
        current = self.head
        count = 0
        while current and count < position -1:
            current = current.next
            count += 1

        if current is None:
            print("Position out of bounds")
            return
        
        new_node.next = current.next        # Connect new node to next node
        new_node.prev = current             # Connect new node to current node
        if current.next:
            current.next.prev = new_node    # Update next node's to prev pointer
        current.next = new_node             # Connect current node to new node
