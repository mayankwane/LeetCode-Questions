
import heapq

class Solution:
    def mergeKLists(self, lists):
        min_heap = []

        dummy = ListNode(-1)
        current = dummy

        for i, node in enumerate(lists):
            if node:
                heapq.heappush(min_heap, (node.val, i, node))

        while min_heap:
            val, i, node = heapq.heappop(min_heap)

            current.next = node
            current = current.next

            if node.next:
                heapq.heappush(min_heap, (node.next.val, i, node.next))

        current.next = None

        return dummy.next
