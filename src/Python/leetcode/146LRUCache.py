class LinkNode:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.next = None
        self.pre = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.listLength = 0
        self.hashMap = {}
        self.listHead = LinkNode(0, 0)
        self.listTail = LinkNode(0, 0)
        self.listHead.next = self.listTail
        self.listTail.pre = self.listHead

    def get(self, key: int) -> int:
        if key in self.hashMap:
            node = self.hashMap.get(key)
            self.moveToFirst(node)
            return node.value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.hashMap:
            node = self.hashMap.get(key)
            node.value = value
            self.moveToFirst(node)
            return node.value
        if self.listLength == self.capacity:
            self.removeTail()

        newNode = LinkNode(key, value)
        self.insertToHead(newNode)

    def removeFromList(self, node: LinkNode) -> LinkNode:
        preNode = node.pre
        nextNode = node.next
        preNode.next = nextNode
        nextNode.pre = preNode
        del self.hashMap[node.key]
        self.listLength -= 1

    def insertToHead(self, node: LinkNode) -> None:
        secondNode = self.listHead.next
        self.listHead.next = node
        node.next = secondNode
        node.pre = self.listHead
        secondNode.pre = node
        self.hashMap[node.key] = node
        self.listLength += 1

    def moveToFirst(self, node: LinkNode) -> None:
        self.removeFromList(node)
        self.insertToHead(node)

    def removeTail(self) -> None:
        lastNode = self.listTail.pre
        self.removeFromList(lastNode)


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

lRUCache = LRUCache(2)
lRUCache.put(1, 1)
lRUCache.put(2, 2)
lRUCache.get(1)
lRUCache.put(3, 3)
lRUCache.get(2)
lRUCache.put(4, 4)
lRUCache.get(1)
lRUCache.get(3)
lRUCache.get(4)
