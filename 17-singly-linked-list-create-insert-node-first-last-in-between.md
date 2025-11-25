
# Lesson 17: Create and Insert Node in Singly Linked List (First, Last, In-Between)  
*(File: 17-singly-linked-list-create-insert-node-first-last-in-between.md)*

---

## Introduction
Insertion is one of the fundamental operations in a singly linked list.  
We can insert a new node at:
- The **beginning** (first position).  
- The **end** (last position).  
- A specific **in-between position** (after a given node).  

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

### Insert at Beginning
1. Create a new node.  
2. Set newNode->next = head.  
3. Update head = newNode.  

### Insert at End
1. Create a new node.  
2. Traverse list until last node.  
3. Set last->next = newNode.  
4. newNode->next = NULL.  

### Insert In-Between (after a given position)
1. Traverse list until the desired position.  
2. Create a new node.  
3. Set newNode->next = current->next.  
4. Set current->next = newNode.  

---

## ASCII Diagram Examples

### Insert at Beginning
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   20    | Next:addr2 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+

Insert 10 at beginning:

After:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr1 -> | Data: |   20    | Next:addr2 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

### Insert at End
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+

Insert 30 at end:

After:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:addr3 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

### Insert In-Between (after position 2)
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+

Insert 20 after position 1:

After:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:addr3 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

## Flowchart: Insert Node
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| Choose insertion type   |
+-------------------------+
           |
           v
+-------------------------+
| If beginning:           |
| newNode->next = head    |
| head = newNode          |
+-------------------------+
           |
           v
+-------------------------+
| If end:                 |
| Traverse to last node   |
| last->next = newNode    |
+-------------------------+
           |
           v
+-------------------------+
| If in-between:          |
| Traverse to position    |
| newNode->next = curr->next |
| curr->next = newNode    |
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

// Insert at beginning
void insertBeginning(struct Node** headRef, int value) {
    struct Node* newNode = createNode(value);
    newNode->next = *headRef;
    *headRef = newNode;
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

// Insert in-between (after position)
void insertAtPosition(struct Node** headRef, int value, int position) {
    if (position <= 0) {
        printf("Invalid position\n");
        return;
    }
    if (position == 1) {
        insertBeginning(headRef, value);
        return;
    }
    struct Node* temp = *headRef;
    int index = 1;
    while (temp != NULL && index < position - 1) {
        temp = temp->next;
        index++;
    }
    if (temp == NULL) {
        printf("Position out of bounds\n");
        return;
    }
    struct Node* newNode = createNode(value);
    newNode->next = temp->next;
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

int main() {
    struct Node* head = NULL;

    // Insert at beginning
    insertBeginning(&head, 30);
    insertBeginning(&head, 20);
    insertBeginning(&head, 10);

    printf("List after inserting at beginning:\n");
    printList(head);

    // Insert at end
    insertEnd(&head, 40);
    insertEnd(&head, 50);

    printf("List after inserting at end:\n");
    printList(head);

    // Insert in-between
    insertAtPosition(&head, 25, 3);

    printf("List after inserting at position 3:\n");
    printList(head);

    return 0;
}
```

---

## Summary
- Nodes can be inserted at the beginning, end, or in-between positions.  
- Each insertion requires careful pointer updates.  
- ASCII diagrams illustrate before and after insertion clearly.  
- Flowchart shows the logic for different insertion types.  
- C program demonstrates all three insertion operations.  

--- 
