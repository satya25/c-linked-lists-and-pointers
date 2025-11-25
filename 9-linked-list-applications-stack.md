# Lesson 9: Applications of Linked Lists  Stack Implementation  
*(File: 9-linked-list-applications-stack.md)*

---

##  Introduction
A **stack** is a linear data structure that follows the **LIFO (Last In, First Out)** principle.  
- **Push**  Insert an element onto the stack.  
- **Pop**  Remove the most recently inserted element.  
- **Peek/Top**  View the top element without removing it.  

Stacks can be implemented using arrays or linked lists.  
Here, we use a **singly linked list** for stack implementation.

---

##  Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

##  Stack Operations Using Linked List

### 1. Push (Insert at Beginning)
**Algorithm:**
1. Create a new node.  
2. Set newNode->next = top.  
3. Update top = newNode.  

**ASCII Diagram:**
```
Before (empty stack):
top -> NULL

Push 10:
top -> +-------+---------+
        | Data: |   10    |
        | Next: |  NULL   |
        +-------+---------+

Push 20:
top -> +-------+---------+    +-------+---------+
        | Data: |   20    | -> | Data: |   10    |
        | Next: |  addr1  |    | Next: |  NULL   |
        +-------+---------+    +-------+---------+
```

---

### 2. Pop (Delete from Beginning)
**Algorithm:**
1. If stack empty  underflow.  
2. Else temp = top.  
3. top = top->next.  
4. free(temp).  

**ASCII Diagram:**
```
Before:
top -> +-------+---------+    +-------+---------+
        | Data: |   20    | -> | Data: |   10    |
        | Next: |  addr1  |    | Next: |  NULL   |
        +-------+---------+    +-------+---------+

Pop:
Remove node 20
top -> +-------+---------+
        | Data: |   10    |
        | Next: |  NULL   |
        +-------+---------+
```

---

### 3. Peek (View Top Element)
**Algorithm:**
1. If stack empty  no element.  
2. Else return top->data.  

**ASCII Diagram:**
```
Stack:
top -> +-------+---------+    +-------+---------+
        | Data: |   30    | -> | Data: |   20    |
        | Next: |  addr2  |    | Next: |  addr3  |
        +-------+---------+    +-------+---------+

Peek:
Top element = 30
```

---

##  Flowchart: Push Operation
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
| newNode->next = top     |
+-------------------------+
           |
           v
+-------------------------+
| top = newNode           |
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

struct Node* top = NULL;

// Create a new node
struct Node* createNode(int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->next = NULL;
    return newNode;
}

// Push operation
void push(int value) {
    struct Node* newNode = createNode(value);
    newNode->next = top;
    top = newNode;
    printf("Pushed %d onto stack\n", value);
}

// Pop operation
void pop() {
    if (top == NULL) {
        printf("Stack Underflow\n");
        return;
    }
    struct Node* temp = top;
    printf("Popped %d from stack\n", temp->data);
    top = top->next;
    free(temp);
}

// Peek operation
void peek() {
    if (top == NULL) {
        printf("Stack is empty\n");
        return;
    }
    printf("Top element is %d\n", top->data);
}

// Print stack
void printStack() {
    struct Node* temp = top;
    printf("Stack: ");
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

int main() {
    push(10);
    push(20);
    push(30);
    printStack();

    peek();

    pop();
    printStack();

    pop();
    printStack();

    pop();
    printStack();

    pop(); // Underflow case

    return 0;
}
```

---

##  Summary
- Stack follows **LIFO principle**.  
- Implemented using linked list by inserting/deleting at the beginning.  
- Operations: **Push, Pop, Peek**.  
- ASCII diagrams show stack growth and shrinkage.  
- C program demonstrates all stack operations with edge case handling.  

--- 