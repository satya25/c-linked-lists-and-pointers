
# Lesson 10: Applications of Linked Lists  Queue Implementation  
*(File: 10-linked-list-applications-queue.md)*

---

##  Introduction
A **queue** is a linear data structure that follows the **FIFO (First In, First Out)** principle.  
- **Enqueue**  Insert an element at the rear (end).  
- **Dequeue**  Remove an element from the front (beginning).  
- **Peek/Front**  View the front element without removing it.  

Queues can be implemented using arrays or linked lists.  
Here, we use a **singly linked list** for queue implementation.

---

##  Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

We maintain two pointers:
- **front**  points to the first node.  
- **rear**  points to the last node.  

---

##  Queue Operations Using Linked List

### 1. Enqueue (Insert at End)
**Algorithm:**
1. Create a new node.  
2. If queue empty  front = rear = newNode.  
3. Else rear->next = newNode; rear = newNode.  

**ASCII Diagram:**
```
Before (empty queue):
front -> NULL
rear  -> NULL

Enqueue 10:
front -> +-------+---------+
         | Data: |   10    |
         | Next: |  NULL   |
         +-------+---------+
rear ----^

Enqueue 20:
front -> +-------+---------+    +-------+---------+
         | Data: |   10    | -> | Data: |   20    |
         | Next: |  addr2  |    | Next: |  NULL   |
         +-------+---------+    +-------+---------+
rear ----------------------------^
```

---

### 2. Dequeue (Delete from Beginning)
**Algorithm:**
1. If queue empty  underflow.  
2. Else temp = front.  
3. front = front->next.  
4. If front == NULL  rear = NULL.  
5. free(temp).  

**ASCII Diagram:**
```
Before:
front -> +-------+---------+    +-------+---------+
         | Data: |   10    | -> | Data: |   20    |
         | Next: |  addr2  |    | Next: |  NULL   |
         +-------+---------+    +-------+---------+
rear ----------------------------^

Dequeue:
Remove node 10
front -> +-------+---------+
         | Data: |   20    |
         | Next: |  NULL   |
         +-------+---------+
rear ----^
```

---

### 3. Peek (View Front Element)
**Algorithm:**
1. If queue empty  no element.  
2. Else return front->data.  

**ASCII Diagram:**
```
Queue:
front -> +-------+---------+    +-------+---------+
         | Data: |   30    | -> | Data: |   40    |
         | Next: |  addr2  |    | Next: |  NULL   |
         +-------+---------+    +-------+---------+
rear ----------------------------^

Peek:
Front element = 30
```

---

##  Flowchart: Enqueue Operation
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| Create new node         |
+-------------------------+
           |
           v
+-------------------------+
| If queue empty          |
| front = rear = newNode  |
+-------------------------+
           |
           v
+-------------------------+
| Else rear->next=newNode |
| rear=newNode            |
+-------------------------+
           |
           v
+-------------------------+
| End                     |
+-------------------------+
```

---

##  Full Working Program in C
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

struct Node* front = NULL;
struct Node* rear = NULL;

// Create a new node
struct Node* createNode(int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->next = NULL;
    return newNode;
}

// Enqueue operation
void enqueue(int value) {
    struct Node* newNode = createNode(value);
    if (rear == NULL) {
        front = rear = newNode;
    } else {
        rear->next = newNode;
        rear = newNode;
    }
    printf("Enqueued %d\n", value);
}

// Dequeue operation
void dequeue() {
    if (front == NULL) {
        printf("Queue Underflow\n");
        return;
    }
    struct Node* temp = front;
    printf("Dequeued %d\n", temp->data);
    front = front->next;
    if (front == NULL) {
        rear = NULL;
    }
    free(temp);
}

// Peek operation
void peek() {
    if (front == NULL) {
        printf("Queue is empty\n");
        return;
    }
    printf("Front element is %d\n", front->data);
}

// Print queue
void printQueue() {
    struct Node* temp = front;
    printf("Queue: ");
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

int main() {
    enqueue(10);
    enqueue(20);
    enqueue(30);
    printQueue();

    peek();

    dequeue();
    printQueue();

    dequeue();
    printQueue();

    dequeue();
    printQueue();

    dequeue(); // Underflow case

    return 0;
}
```

---

##  Summary
- Queue follows **FIFO principle**.  
- Implemented using linked list by inserting at end and deleting at beginning.  
- Operations: **Enqueue, Dequeue, Peek**.  
- ASCII diagrams show queue growth and shrinkage with `front` and `rear` pointers.  
- C program demonstrates all queue operations with edge case handling.  

---
