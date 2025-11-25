
# Lesson 18: Create and Delete Node in Singly Linked List (First, Last, Any Node)  
*(File: 18-singly-linked-list-create-delete-first-last-any-node.md)*

---

## Introduction
Deletion is another fundamental operation in a singly linked list.  
We can delete a node at:
- The **beginning** (first node).  
- The **end** (last node).  
- A specific **in-between position** (any node by position or value).  

---

## Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

## Algorithm

### Delete from Beginning
1. If list is empty  no deletion.  
2. Else:  
   - temp = head.  
   - head = head->next.  
   - free(temp).  

### Delete from End
1. If list is empty  no deletion.  
2. If only one node  free node, head = NULL.  
3. Else:  
   - Traverse to second-last node.  
   - secondLast->next = NULL.  
   - free(last).  

### Delete Any Node (by position)
1. If position == 1  delete beginning.  
2. Else:  
   - Traverse to (position-1)th node.  
   - temp = current->next.  
   - current->next = temp->next.  
   - free(temp).  

---

## ASCII Diagram Examples

### Delete from Beginning
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+

After deleting first node (10):
head -> +-------+---------+---------+
        | Data: |   20    | Next:NULL
        +-------+---------+---------+
```

### Delete from End
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+

After deleting last node (20):
head -> +-------+---------+---------+
        | Data: |   10    | Next:NULL
        +-------+---------+---------+
```

### Delete Any Node (position 2)
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:addr3 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+

After deleting node at position 2 (20):
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr3 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+
```

---

## Flowchart: Delete Node
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| Choose deletion type    |
+-------------------------+
           |
           v
+-------------------------+
| If beginning:           |
| head = head->next       |
| free(temp)              |
+-------------------------+
           |
           v
+-------------------------+
| If end:                 |
| Traverse to second-last |
| secondLast->next = NULL |
| free(last)              |
+-------------------------+
           |
           v
+-------------------------+
| If any position:        |
| Traverse to pos-1 node  |
| current->next = temp->next |
| free(temp)              |
+-------------------------+
           |
           v
+-------------------------+
| End                     |
+-------------------------+
```

---

## Full Working Program in C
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
    newNode->data = value;
    newNode->next = NULL;
    return newNode;
}

// Insert at end
void insertEnd(struct Node** headRef, int value) {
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

// Print list
void printList(struct Node* head) {
    struct Node* temp = head;
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

// Delete from beginning
void deleteBeginning(struct Node** headRef) {
    if (*headRef == NULL) return;
    struct Node* temp = *headRef;
    *headRef = temp->next;
    free(temp);
}

// Delete from end
void deleteEnd(struct Node** headRef) {
    if (*headRef == NULL) return;
    struct Node* temp = *headRef;
    if (temp->next == NULL) {
        free(temp);
        *headRef = NULL;
        return;
    }
    while (temp->next->next != NULL) {
        temp = temp->next;
    }
    free(temp->next);
    temp->next = NULL;
}

// Delete at position
void deleteAtPosition(struct Node** headRef, int position) {
    if (*headRef == NULL || position <= 0) return;
    struct Node* temp = *headRef;
    if (position == 1) {
        *headRef = temp->next;
        free(temp);
        return;
    }
    int index = 1;
    while (temp != NULL && index < position - 1) {
        temp = temp->next;
        index++;
    }
    if (temp == NULL || temp->next == NULL) return;
    struct Node* nodeToDelete = temp->next;
    temp->next = nodeToDelete->next;
    free(nodeToDelete);
}

int main() {
    struct Node* head = NULL;

    insertEnd(&head, 10);
    insertEnd(&head, 20);
    insertEnd(&head, 30);

    printf("Original List:\n");
    printList(head);

    printf("Deleting from beginning:\n");
    deleteBeginning(&head);
    printList(head);

    printf("Deleting from end:\n");
    deleteEnd(&head);
    printList(head);

    printf("Deleting node at position 1:\n");
    deleteAtPosition(&head, 1);
    printList(head);

    return 0;
}
```

---

## Summary
- Deletion can be performed at the beginning, end, or any position.  
- Requires careful pointer updates and freeing memory.  
- ASCII diagrams illustrate before and after deletion clearly.  
- Flowchart shows the logic for different deletion types.  
- C program demonstrates all three deletion operations.  

--- 