class LRUCache:
    class Node:
        def __init__(self, key:int, val: int, next: "Node | None" = None):
            self.key = key
            self.val = val
            self.next = next


    def __init__(self, capacity: int):
        self.head = None
        self.capacity = capacity
        self.count = 0

    def get(self, key: int) -> int:
        def dfs(key, head):
            if not head:
                return -1
            if head.key == key:
                return head.val
            else:
                return dfs(key, head.next)
        return dfs(key, self.head)

    def put(self, key: int, value: int) -> None:
        
        def dlt(head, prev):
            if not head.next:
                prev.next = None
                return None
            return dlt(head.next, head)
        
        new_head = self.Node(key, value)
        if self.capacity == 1:
            self.count = 1
            self.head = new_head
        elif self.capacity == 0:
            return
        elif self.count >= self.capacity:
            dlt(self.head, None)
            new_head.next = self.head
            self.head = new_head
            self.count += 1
        else:
            new_head.next = self.head
            self.head = new_head
            self.count += 1
