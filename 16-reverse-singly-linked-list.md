
# Lesson 16: Reverse a Singly Linked List  
*(File: 16-reverse-singly-linked-list.md)*

---

## Introduction
Reversing a singly linked list means changing the direction of the `next` pointers so that the last node becomes the head and the head becomes the last node.  
This is a common operation used in many algorithms and interview problems.

---

## Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

## Algorithm (Iterative Approach)
1. Initialize three pointers:  
   - `prev = NULL`  
   - `current = head`  
   - `next = NULL`  
2. While `current != NULL`:  
   - Save `next = current->next`.  
   - Reverse pointer: `current->next = prev`.  
   - Move `prev = current`.  
   - Move `current = next`.  
3. At the end, set `head = prev`.  

---

## ASCII Diagram Example

### Before Reversal
```
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:addr3 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

### After Reversal
```
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   30    | Next:addr2 -> | Data: |   20    | Next:addr3 -> | Data: |   10    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

## Flowchart: Reverse Linked List
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| prev = NULL             |
| current = head          |
+-------------------------+
           |
           v
+-------------------------+
| While current != NULL   |
+-------------------------+
           |
           v
+-------------------------+
| next = current->next    |
+-------------------------+
           |
           v
+-------------------------+
| current->next = prev    |
+-------------------------+
           |
           v
+-------------------------+
| prev = current          |
| current = next          |
+-------------------------+
           |
           v
+-------------------------+
| head = prev             |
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

// Reverse list
void reverseList(struct Node** headRef) {
    struct Node* prev = NULL;
    struct Node* current = *headRef;
    struct Node* next = NULL;

    while (current != NULL) {
        next = current->next;     // Save next
        current->next = prev;     // Reverse pointer
        prev = current;           // Move prev forward
        current = next;           // Move current forward
    }
    *headRef = prev;
}

int main() {
    struct Node* head = NULL;

    insertEnd(&head, 10);
    insertEnd(&head, 20);
    insertEnd(&head, 30);

    printf("Original List:\n");
    printList(head);

    reverseList(&head);

    printf("Reversed List:\n");
    printList(head);

    return 0;
}
```

---

## Summary
- Reversing a singly linked list requires pointer manipulation.  
- Iterative approach uses three pointers: `prev`, `current`, `next`.  
- ASCII diagrams illustrate before and after reversal clearly.  
- Flowchart shows the step-by-step logic.  
- C program demonstrates reversal of a singly linked list.  

---
