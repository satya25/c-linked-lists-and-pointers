
# Lesson 7: Doubly Linked List  Insertion  
*(File: 7-doubly-linked-list-insertion.md)*

---

##  Introduction
A **doubly linked list (DLL)** is a sequence of nodes where each node contains:
- **Data**  the actual value.  
- **Prev pointer**  address of the previous node.  
- **Next pointer**  address of the next node.  

This allows traversal in **both directions** (forward and backward).  
In this lesson, we focus on **insertion operations**:
- Insert at beginning  
- Insert at end  
- Insert at a given position  

---

##  Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* prev;     // Pointer to previous node
    struct Node* next;     // Pointer to next node
};
```

---

##  Insertion Operations

### 1. Insert at Beginning
**Algorithm:**
1. Create a new node.  
2. Set newNode->next = head.  
3. Set newNode->prev = NULL.  
4. If head != NULL  head->prev = newNode.  
5. Update head = newNode.  

**ASCII Diagram:**
```
Before:
head -> +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr2
        +-------+---------+---------+
                 |
                 v
        +-------+---------+---------+
        | Data: |   20    | Prev:addr1| Next:NULL
        +-------+---------+---------+

Insert 5 at beginning:

After:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   5     | Prev:NULL| Next:addr1 -> | Data: |   10    | Prev:addr0| Next:addr2 -> | Data: |   20    |
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

### 2. Insert at End
**Algorithm:**
1. Create a new node.  
2. Traverse to the last node.  
3. Set last->next = newNode.  
4. Set newNode->prev = last.  
5. Set newNode->next = NULL.  

**ASCII Diagram:**
```
Before:
head -> [10] <-> [20]

Insert 30 at end:

After:
head -> [10] <-> [20] <-> [30]
```

Expanded box view:
```
+-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
| Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    | Prev:addr1| Next:addr3 -> | Data: |   30    |
+-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

### 3. Insert at Position (1-based index)
**Algorithm:**
1. If position == 1  insert at beginning.  
2. Else traverse to (position-1)th node (prev).  
3. newNode->next = prev->next.  
4. newNode->prev = prev.  
5. prev->next->prev = newNode.  
6. prev->next = newNode.  

**ASCII Diagram (Insert 25 at position 3):**
```
Before:
head -> [10] <-> [20] <-> [30]

Insert 25 at position 3:

After:
head -> [10] <-> [20] <-> [25] <-> [30]
```

Expanded box view:
```
+-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
| Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    | Prev:addr1| Next:addr3 -> | Data: |   25    | Prev:addr2| Next:addr4 -> | Data: |   30    |
+-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

##  Flowchart: Insert at Beginning (DLL)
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
| newNode->next = head    |
| newNode->prev = NULL    |
+-------------------------+
           |
           v
+-------------------------+
| If head != NULL         |
| head->prev = newNode    |
+-------------------------+
           |
           v
+-------------------------+
| head = newNode          |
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

// Print list forward
void printList(struct Node* head) {
    struct Node* temp = head;
    printf("Forward DLL: ");
    while (temp != NULL) {
        printf("[%d] <-> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

// Insert at beginning
void insertAtBeginning(struct Node** headRef, int value) {
    struct Node* newNode = createNode(value);
    newNode->next = *headRef;
    if (*headRef != NULL) {
        (*headRef)->prev = newNode;
    }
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
    newNode->prev = temp;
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
    struct Node* temp = *headRef;
    int index = 1;
    while (index < position - 1 && temp != NULL) {
        temp = temp->next;
        index++;
    }
    if (temp == NULL) {
        printf("Position out of bounds\n");
        return;
    }
    struct Node* newNode = createNode(value);
    newNode->next = temp->next;
    newNode->prev = temp;
    if (temp->next != NULL) {
        temp->next->prev = newNode;
    }
    temp->next = newNode;
}

int main() {
    struct Node* head = NULL;

    insertAtBeginning(&head, 10);
    insertAtBeginning(&head, 5);
    printList(head);

    insertAtEnd(&head, 20);
    insertAtEnd(&head, 30);
    printList(head);

    insertAtPosition(&head, 3, 15);
    printList(head);

    return 0;
}
```

---

##  Summary
- Doubly linked lists allow traversal in both directions.  
- Insertion can be done at beginning, end, or specific position.  
- ASCII diagrams show **Data, Prev, Next** fields clearly.  
- Flowchart illustrates insertion logic step by step.  
- C program demonstrates all insertion operations with edge case handling.  

---

