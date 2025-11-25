
# Lesson 4: Circular Linked List  Creation and Insertion  
*(File: 4-circular-linked-list-creation-insertion.md)*

---

##  Introduction
A **circular linked list** is a variation of the linked list where the **last node points back to the first node** instead of `NULL`.  
This creates a circular chain of nodes, allowing traversal to continue indefinitely.

Types:
- **Singly Circular Linked List**  last node points to head.  
- **Doubly Circular Linked List**  last node points to head and head points back to last.

In this lesson, we focus on **singly circular linked list creation and insertion**.

---

##  Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

##  Creation of Circular Linked List
**Algorithm:**
1. Create nodes using `malloc()`.  
2. Link each nodes `next` to the next node.  
3. For the last node, set `next = head`.  

**ASCII Diagram:**
```
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+    +-------+---------+
```
 Notice: The last node (30) points back to head, forming a circle.

---

##  Insertion Operations

### 1. Insert at Beginning
**Algorithm:**
1. Create a new node.  
2. Traverse to the last node.  
3. Set newNode->next = head.  
4. Update last->next = newNode.  
5. Update head = newNode.  

**ASCII Diagram:**
```
Before:
head -> [10] -> [20] -> [30] -> (back to head)

Insert 5 at beginning:
newNode(5).next = head (10)
last(30).next = newNode(5)
head = newNode(5)

After:
head -> [5] -> [10] -> [20] -> [30] -> (back to head)
```

---

### 2. Insert at End
**Algorithm:**
1. Create a new node.  
2. Traverse to the last node.  
3. Set last->next = newNode.  
4. Set newNode->next = head.  

**ASCII Diagram:**
```
Before:
head -> [10] -> [20] -> [30] -> (back to head)

Insert 40 at end:
last(30).next = newNode(40)
newNode(40).next = head(10)

After:
head -> [10] -> [20] -> [30] -> [40] -> (back to head)
```

---

### 3. Insert at Position (1-based index)
**Algorithm:**
1. If position == 1  insert at beginning.  
2. Else traverse to (position-1)th node.  
3. Link newNode between prev and next.  

**ASCII Diagram (Insert 25 at position 3):**
```
Before:
head -> [10] -> [20] -> [30] -> (back to head)

Insert 25 at position 3:
prev = node 20
newNode(25).next = prev->next (30)
prev->next = newNode(25)

After:
head -> [10] -> [20] -> [25] -> [30] -> (back to head)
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

// Create a new node
struct Node* createNode(int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->next = NULL;
    return newNode;
}

// Print circular list (stop when back to head)
void printList(struct Node* head) {
    if (head == NULL) {
        printf("List is empty\n");
        return;
    }
    struct Node* temp = head;
    printf("Circular List: ");
    do {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    } while (temp != head);
    printf("(back to head)\n");
}

// Insert at beginning
void insertAtBeginning(struct Node** headRef, int value) {
    struct Node* newNode = createNode(value);
    if (*headRef == NULL) {
        *headRef = newNode;
        newNode->next = newNode; // points to itself
        return;
    }
    struct Node* last = *headRef;
    while (last->next != *headRef) {
        last = last->next;
    }
    newNode->next = *headRef;
    last->next = newNode;
    *headRef = newNode;
}

// Insert at end
void insertAtEnd(struct Node** headRef, int value) {
    struct Node* newNode = createNode(value);
    if (*headRef == NULL) {
        *headRef = newNode;
        newNode->next = newNode;
        return;
    }
    struct Node* last = *headRef;
    while (last->next != *headRef) {
        last = last->next;
    }
    last->next = newNode;
    newNode->next = *headRef;
}

// Insert at position
void insertAtPosition(struct Node** headRef, int position, int value) {
    if (position <= 0) {
        printf("Invalid position\n");
        return;
    }
    if (position == 1) {
        insertAtBeginning(headRef, value);
        return;
    }
    struct Node* newNode = createNode(value);
    struct Node* temp = *headRef;
    int index = 1;
    while (index < position - 1 && temp->next != *headRef) {
        temp = temp->next;
        index++;
    }
    newNode->next = temp->next;
    temp->next = newNode;
}

int main() {
    struct Node* head = NULL;

    // Create circular list
    insertAtEnd(&head, 10);
    insertAtEnd(&head, 20);
    insertAtEnd(&head, 30);
    printList(head);

    // Insert at beginning
    insertAtBeginning(&head, 5);
    printList(head);

    // Insert at end
    insertAtEnd(&head, 40);
    printList(head);

    // Insert at position
    insertAtPosition(&head, 3, 25);
    printList(head);

    return 0;
}
```

---

##  Summary
- Circular linked lists connect the last node back to the head.  
- Insertion can be done at beginning, end, or specific position.  
- Traversal requires stopping when we return to head.  
- ASCII diagrams help visualize the circular nature of the list.  
- C program demonstrates creation and insertion operations.  

---
