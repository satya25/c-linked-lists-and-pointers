
# Lesson 19: Traversal in Doubly Linked List (Forward and Backward)  
*(File: 19-doubly-linked-list-traversal.md)*

---

## Introduction
A **doubly linked list** allows traversal in both directions because each node contains two pointers:
- `prev`  points to the previous node.  
- `next`  points to the next node.  

This makes it possible to traverse the list **forward (head to tail)** and **backward (tail to head)**.

---

## Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* prev;     // Pointer to previous node
    struct Node* next;     // Pointer to next node
};
```

---

## Algorithm

### Forward Traversal
1. Start from `head`.  
2. While current != NULL:  
   - Print current->data.  
   - Move current = current->next.  

### Backward Traversal
1. Start from `tail` (last node).  
2. While current != NULL:  
   - Print current->data.  
   - Move current = current->prev.  

---

## ASCII Diagram Example

### Doubly Linked List
```
head -> +-------+---------+---------+---------+    +-------+---------+---------+---------+    +-------+---------+---------+---------+
        | Data: |   10    | Prev:NULL | Next:addr2 -> | Data: |   20    | Prev:addr1 | Next:addr3 -> | Data: |   30    | Prev:addr2 | Next:NULL
        +-------+---------+---------+---------+    +-------+---------+---------+---------+    +-------+---------+---------+---------+
```

### Forward Traversal
```
Output: 10 -> 20 -> 30
```

### Backward Traversal
```
Output: 30 -> 20 -> 10
```

---

## Flowchart: Traversal in Doubly Linked List
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| Forward Traversal       |
| current = head          |
+-------------------------+
           |
           v
+-------------------------+
| While current != NULL   |
| print data              |
| current = current->next |
+-------------------------+
           |
           v
+-------------------------+
| Backward Traversal      |
| current = tail          |
+-------------------------+
           |
           v
+-------------------------+
| While current != NULL   |
| print data              |
| current = current->prev |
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
    struct Node* prev;
    struct Node* next;
};

// Create a new node
struct Node* createNode(int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->prev = NULL;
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
    newNode->prev = temp;
}

// Forward traversal
void traverseForward(struct Node* head) {
    struct Node* temp = head;
    printf("Forward Traversal: ");
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

// Backward traversal
void traverseBackward(struct Node* head) {
    if (head == NULL) return;
    struct Node* temp = head;
    while (temp->next != NULL) {
        temp = temp->next;
    }
    printf("Backward Traversal: ");
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->prev;
    }
    printf("NULL\n");
}

int main() {
    struct Node* head = NULL;

    insertEnd(&head, 10);
    insertEnd(&head, 20);
    insertEnd(&head, 30);

    traverseForward(head);
    traverseBackward(head);

    return 0;
}
```

---

## Summary
- Doubly linked lists allow traversal in both directions.  
- Forward traversal starts from head and moves via `next`.  
- Backward traversal starts from tail and moves via `prev`.  
- ASCII diagram illustrates bidirectional links.  
- Flowchart shows traversal logic.  
- C program demonstrates forward and backward traversal.  

--- 
