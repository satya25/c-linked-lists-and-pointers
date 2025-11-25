# Lesson 2: Linked List  Insertion and Deletion (Singly Linked List)
(File: 2-linked-list-insertion-deletion.md)

---

## Introduction
A singly linked list is a sequence of nodes where each node stores data and a pointer to the next node. In this lesson, we learn how to insert and delete nodes at the beginning, middle (specific position), and end of the list, with clear ASCII diagrams and a full working C program.

Each node:
- data: integer value
- next: pointer to the next node

---

## Node structure and core ideas
```c
struct Node {
    int data;
    struct Node* next;
};
```
- head: pointer to the first node (NULL if empty)
- tail: last node has next = NULL
- traversal: start at head and move via next pointers until NULL

---

## Visual: Example list state
```
Empty list:
NULL

List with three nodes:
[10] -> [20] -> [30] -> NULL
```

---

## Insertion operations overview
We will cover:
- Insert at beginning
- Insert at end
- Insert at a given position (1-based index)

### Insert at beginning
Algorithm:
1. Create a new node.
2. Set newNode->next = head.
3. Update head = newNode.

ASCII:
```
Before:
head
 |
 v
NULL

Insert 10 at beginning:
newNode(10).next = head (NULL)
head = newNode

After:
head
 |
 v
[10] -> NULL
```

With existing list:
```
Before:
[10] -> [20] -> [30] -> NULL

Insert 5 at beginning:
newNode(5).next = head (points to 10)
head = newNode(5)

After:
[5] -> [10] -> [20] -> [30] -> NULL
```

### Insert at end
Algorithm:
1. Create a new node with next = NULL.
2. If list is empty, head = newNode.
3. Else traverse to last node (node->next == NULL) and set last->next = newNode.

ASCII:
```
Before:
[10] -> [20] -> NULL

Insert 30 at end:
Traverse to 20 (last)
20.next = newNode(30)
30.next = NULL

After:
[10] -> [20] -> [30] -> NULL
```

Empty list case:
```
Before:
NULL

Insert 10 at end:
head = newNode(10), newNode.next = NULL

After:
[10] -> NULL
```

### Insert at position (1-based index)
Algorithm:
1. If position == 1, insert at beginning.
2. Else traverse to the (position-1)th node (the node before where we insert).
3. Link new node: newNode->next = prev->next; prev->next = newNode.
4. If (position is beyond list length + 1), handle as invalid.

ASCII (insert 25 at position 3):
```
Before:
Index: 1    2    3
       [10] -> [20] -> [30] -> NULL

Position = 3 (insert before 30)
Prev at index 2 is node 20
newNode(25).next = 20.next (points to 30)
20.next = newNode(25)

After:
[10] -> [20] -> [25] -> [30] -> NULL
```

Edge cases:
- position = 1: same as insert at beginning
- position = length+1: same as insert at end
- position > length+1: invalid (no insertion)

---

## Deletion operations overview
We will cover:
- Delete from beginning
- Delete from end
- Delete at a given position (1-based index)

### Delete from beginning
Algorithm:
1. If head == NULL, list is empty (no deletion).
2. Else temp = head; head = head->next; free(temp).

ASCII:
```
Before:
[5] -> [10] -> [20] -> NULL

Delete beginning:
temp = head (5)
head = head->next (10)
free(5)

After:
[10] -> [20] -> NULL
```

Empty list:
```
Before:
NULL

Delete beginning:
No operation (list already empty)
```

### Delete from end
Algorithm:
1. If head == NULL, empty list.
2. If head->next == NULL, single node: free head; head = NULL.
3. Else traverse to second last node (node->next->next == NULL).
4. free(last); secondLast->next = NULL.

ASCII:
```
Before:
[10] -> [20] -> [30] -> NULL

Delete end:
secondLast = 20, last = 30
free(30)
20.next = NULL

After:
[10] -> [20] -> NULL
```

Single node case:
```
Before:
[10] -> NULL

Delete end:
free(10)
head = NULL

After:
NULL
```

### Delete at position (1-based index)
Algorithm:
1. If position == 1, delete beginning.
2. Else traverse to (position-1)th node (prev) and (position)th node (target).
3. Link: prev->next = target->next; free(target).
4. If position invalid (greater than length), no deletion.

ASCII (delete at position 3):
```
Before:
Index: 1    2    3    4
       [10] -> [20] -> [25] -> [30] -> NULL

Position = 3 (remove 25)
prev = node at index 2 (20)
target = node at index 3 (25)
prev.next = target.next (30)
free(25)

After:
[10] -> [20] -> [30] -> NULL
```

---

## Common pitfalls and best practices
- Always check for NULL before accessing next.
- Handle empty list and single-node list cases.
- For insertion at position, validate position bounds.
- For deletion, avoid memory leaks: free removed nodes.
- For all operations, maintain head pointer carefully.

---

## Full working C program (singly linked list insertion and deletion)
This program implements:
- insert at beginning
- insert at end
- insert at position
- delete beginning
- delete end
- delete at position
- print list
- length helper and bounds checking

```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

// Create a new node
struct Node* createNode(int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    if (!newNode) {
        printf("Memory allocation failed.\n");
        exit(1);
    }
    newNode->data = value;
    newNode->next = NULL;
    return newNode;
}

// Print the list
void printList(struct Node* head) {
    struct Node* temp = head;
    if (temp == NULL) {
        printf("List: NULL\n");
        return;
    }
    printf("List: ");
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

// Get list length
int getLength(struct Node* head) {
    int count = 0;
    struct Node* temp = head;
    while (temp != NULL) {
        count++;
        temp = temp->next;
    }
    return count;
}

// Insert at beginning
void insertAtBeginning(struct Node** headRef, int value) {
    struct Node* newNode = createNode(value);
    newNode->next = *headRef;
    *headRef = newNode;
}

// Insert at end
void insertAtEnd(struct Node** headRef, int value) {
    struct Node* newNode = createNode(value);
    if (*headRef == NULL) {
        *headRef = newNode;
        return;
    }
    struct Node* temp = *headRef;
    while (temp->next != NULL) {
        temp = temp->next;
    }
    temp->next = newNode;
}

// Insert at position (1-based)
void insertAtPosition(struct Node** headRef, int position, int value) {
    if (position <= 0) {
        printf("Invalid position: %d\n", position);
        return;
    }
    if (position == 1) {
        insertAtBeginning(headRef, value);
        return;
    }

    int len = getLength(*headRef);
    if (position > len + 1) {
        printf("Position out of bounds: %d (length %d)\n", position, len);
        return;
    }

    struct Node* newNode = createNode(value);
    struct Node* prev = *headRef;
    int index = 1;
    while (index < position - 1 && prev != NULL) {
        prev = prev->next;
        index++;
    }

    // prev is the (position-1)th node
    newNode->next = prev->next;
    prev->next = newNode;
}

// Delete from beginning
void deleteBeginning(struct Node** headRef) {
    if (*headRef == NULL) {
        printf("List is empty. Nothing to delete at beginning.\n");
        return;
    }
    struct Node* temp = *headRef;
    *headRef = (*headRef)->next;
    free(temp);
}

// Delete from end
void deleteEnd(struct Node** headRef) {
    if (*headRef == NULL) {
        printf("List is empty. Nothing to delete at end.\n");
        return;
    }
    if ((*headRef)->next == NULL) {
        free(*headRef);
        *headRef = NULL;
        return;
    }
    struct Node* prev = *headRef;
    while (prev->next->next != NULL) {
        prev = prev->next;
    }
    // prev is second last, prev->next is last
    struct Node* last = prev->next;
    prev->next = NULL;
    free(last);
}

// Delete at position (1-based)
void deleteAtPosition(struct Node** headRef, int position) {
    if (position <= 0) {
        printf("Invalid position: %d\n", position);
        return;
    }
    if (*headRef == NULL) {
        printf("List is empty. Cannot delete at position %d.\n", position);
        return;
    }
    if (position == 1) {
        deleteBeginning(headRef);
        return;
    }

    int len = getLength(*headRef);
    if (position > len) {
        printf("Position out of bounds: %d (length %d)\n", position, len);
        return;
    }

    struct Node* prev = *headRef;
    int index = 1;
    while (index < position - 1 && prev != NULL) {
        prev = prev->next;
        index++;
    }

    struct Node* target = prev->next;
    prev->next = target->next;
    free(target);
}

int main() {
    struct Node* head = NULL;

    // Demonstration
    printf("Insert at beginning: 10, 5\n");
    insertAtBeginning(&head, 10);
    insertAtBeginning(&head, 5);
    printList(head);

    printf("Insert at end: 20, 30\n");
    insertAtEnd(&head, 20);
    insertAtEnd(&head, 30);
    printList(head);

    printf("Insert at position 3: value 15\n");
    insertAtPosition(&head, 3, 15);
    printList(head);

    printf("Delete beginning\n");
    deleteBeginning(&head);
    printList(head);

    printf("Delete end\n");
    deleteEnd(&head);
    printList(head);

    printf("Delete at position 2\n");
    deleteAtPosition(&head, 2);
    printList(head);

    // Final state
    printf("Final list state:\n");
    printList(head);

    return 0;
}
```

---

## Step-by-step walkthrough with ASCII diagrams

### Starting with empty list
```
NULL
```

### Insert at beginning: 10, then 5
```
Insert 10 at beginning:
[10] -> NULL

Insert 5 at beginning:
[5] -> [10] -> NULL
```

### Insert at end: 20, then 30
```
Before:
[5] -> [10] -> NULL

Insert 20 at end:
[5] -> [10] -> [20] -> NULL

Insert 30 at end:
[5] -> [10] -> [20] -> [30] -> NULL
```

### Insert at position 3: value 15
```
Positions:
1: [5]
2: [10]
3: [20]
4: [30]

Insert 15 at position 3:
Prev at pos 2 is [10]
newNode(15).next = [20]
[10].next = [15]

Result:
[5] -> [10] -> [15] -> [20] -> [30] -> NULL
```

### Delete beginning
```
Before:
[5] -> [10] -> [15] -> [20] -> [30] -> NULL

Delete beginning (remove 5):
[10] -> [15] -> [20] -> [30] -> NULL
```

### Delete end
```
Before:
[10] -> [15] -> [20] -> [30] -> NULL

Delete end (remove 30):
[10] -> [15] -> [20] -> NULL
```

### Delete at position 2
```
Before:
Index: 1    2    3
       [10] -> [15] -> [20] -> NULL

Delete pos 2 (remove 15):
prev at pos 1 is [10]
target at pos 2 is [15]
prev.next = target.next ([20])
free(15)

After:
[10] -> [20] -> NULL
```

---

## Summary
- Insertion and deletion operations require careful pointer updates.
- Always handle empty list and single-node edge cases.
- For position-based operations, validate bounds.
- Free memory for deleted nodes to avoid leaks.

---

