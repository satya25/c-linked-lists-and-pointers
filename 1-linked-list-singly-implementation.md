# Lesson 1: Linked List  Singly Linked List Implementation  
*(File: 1-linked-list-singly-implementation.md)*

---

##  Introduction
A **linked list** is a way of storing a collection of data elements in memory.  
Unlike arrays, which store elements in **contiguous memory locations**, linked lists store elements in **nodes** that are connected using **pointers**.

Each node has two parts:
1. **Data**  stores the actual value.  
2. **Pointer (next)**  stores the address of the next node in the list.  

 A **singly linked list** connects nodes in one direction: each node points to the next node.

---

##  Why Use Linked Lists?
- Dynamic size (can grow or shrink at runtime).  
- Efficient insertion and deletion compared to arrays.  
- Useful for implementing stacks, queues, and other advanced data structures.  

---

##  Structure of a Node in C
```c
#include <stdio.h>
#include <stdlib.h>

// Define a node structure
struct Node {
    int data;              // Data part
    struct Node* next;     // Pointer to next node
};
```

---

##  General Algorithm: Creating a Singly Linked List
```
Begin
    Define a structure for Node with data and next pointer.
    Create a head pointer and set it to NULL.
    For each new element:
        1. Allocate memory for a new node.
        2. Assign data to the node.
        3. Link the new node to the list.
    End For
End
```

---

##  Example Program: Creating and Traversing a Singly Linked List
```c
#include <stdio.h>
#include <stdlib.h>

// Define node structure
struct Node {
    int data;
    struct Node* next;
};

// Function to create a new node
struct Node* createNode(int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->next = NULL;
    return newNode;
}

// Function to print linked list
void printList(struct Node* head) {
    struct Node* temp = head;
    while (temp != NULL) {
        printf("%d -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

int main() {
    // Create nodes
    struct Node* head = createNode(10);
    struct Node* second = createNode(20);
    struct Node* third = createNode(30);

    // Link nodes
    head->next = second;
    second->next = third;

    // Print linked list
    printf("Singly Linked List: ");
    printList(head);

    return 0;
}
```

**Output:**
```
Singly Linked List: 10 -> 20 -> 30 -> NULL
```

---

##  Flowchart: Singly Linked List Creation
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| Define Node structure   |
+-------------------------+
           |
           v
+-------------------------+
| Create head node        |
+-------------------------+
           |
           v
+-------------------------+
| Link nodes sequentially |
+-------------------------+
           |
           v
+-------------------------+
| Traverse and print list |
+-------------------------+
           |
           v
+-------------------------+
| End                     |
+-------------------------+
```

---

##  Key Points for remeber
- Each node is created using **malloc()** (dynamic memory allocation).  
- The **head pointer** always points to the first node.  
- The **last nodes next pointer** is set to **NULL** (end of list).  
- Traversal means moving from head  next  next until NULL.  

---

##  Summary
- A singly linked list is a chain of nodes connected in one direction.  
- It is flexible and allows dynamic memory usage.  
- Basic operations include **creation** and **traversal**.  
- Foundation for advanced operations like insertion, deletion, and searching.  

---
