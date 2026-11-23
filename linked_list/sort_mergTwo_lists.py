class ListNode:

    def __int__ (self, val=0, next=None):
        self.val = val
        self.next = next

    def mergeTwoList (list,list2):
        dummy = ListNode(-1)
        current=dummy

        while list1 &  list2:

            if list1.val < list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next=list2




# # Create an unsorted linked list: 4 -> 2 -> 1 -> 3
# head = ListNode(4)
# head.next = ListNode(2)
# head.next.next = ListNode(1)
# head.next.next.next = ListNode(3)

# print("Original List:")
# LinkedList.print_list(head)

# # Sort the list
# sorted_head = LinkedList.sort_list(head)

# print("\nSorted List:")
# LinkedList.print_list(sorted_head)
