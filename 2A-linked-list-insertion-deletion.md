# Lesson 2: Linked List  Insertion and Deletion (Singly Linked List)  
*(File: 2-linked-list-insertion-deletion.md)*

---

##  Introduction
A **singly linked list** is a sequence of nodes where each node contains:
- **Data**  the actual value.
- **Next pointer**  the address of the next node.

Insertion and deletion are the most important operations in linked lists.  
We will learn how to:
- Insert nodes at the **beginning**, **end**, and **specific positions**.  
- Delete nodes from the **beginning**, **end**, and **specific positions**.  

---

##  Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

##  Insertion Operations

### 1. Insert at Beginning
**Algorithm:**
1. Create a new node.  
2. Set newNode->next = head.  
3. Update head = newNode.  

**ASCII Diagram:**
```
Before:
head -> +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    |
        | Next: |  addr2  |    | Next: |  NULL   |
        +-------+---------+    +-------+---------+

Operation: Insert 5 at beginning

After:
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   5     | -> | Data: |   10    | -> | Data: |   20    |
        | Next: |  addr1  |    | Next: |  addr2  |    | Next: |  NULL   |
        +-------+---------+    +-------+---------+    +-------+---------+
```

---

### 2. Insert at End
**Algorithm:**
1. Create a new node with next = NULL.  
2. Traverse to the last node.  
3. Set last->next = newNode.  

**ASCII Diagram:**
```
Before:
head -> +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    |
        | Next: |  addr2  |    | Next: |  NULL   |
        +-------+---------+    +-------+---------+

Operation: Insert 30 at end

After:
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  NULL   |
        +-------+---------+    +-------+---------+    +-------+---------+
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
head -> [10] -> [20] -> [30] -> NULL

Operation:
Insert 25 at position 3 (between 20 and 30)

After:
head -> [10] -> [20] -> [25] -> [30] -> NULL
```

---

##  Deletion Operations

### 1. Delete from Beginning
**Algorithm:**
1. If head == NULL  empty list.  
2. Else temp = head; head = head->next; free(temp).  

**ASCII Diagram:**
```
Before:
head -> [5] -> [10] -> [20] -> NULL

Delete beginning (remove 5):
head -> [10] -> [20] -> NULL
```

---

### 2. Delete from End
**Algorithm:**
1. If head == NULL  empty list.  
2. If single node  free head, head = NULL.  
3. Else traverse to second last node, free last, set secondLast->next = NULL.  

**ASCII Diagram:**
```
Before:
head -> [10] -> [20] -> [30] -> NULL

Delete end (remove 30):
head -> [10] -> [20] -> NULL
```

---

### 3. Delete at Position
**Algorithm:**
1. If position == 1  delete beginning.  
2. Else traverse to (position-1)th node.  
3. Remove target node by linking prev->next = target->next.  
4. Free target.  

**ASCII Diagram (Delete at position 2):**
```
Before:
head -> [10] -> [15] -> [20] -> NULL

Delete position 2 (remove 15):
head -> [10] -> [20] -> NULL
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

// Print list
void printList(struct Node* head) {
    struct Node* temp = head;
    printf("List: ");
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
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

// Insert at position
void insertAtPosition(struct Node** headRef, int position, int value) {
    if (position == 1) {
        insertAtBeginning(headRef, value);
        return;
    }
    struct Node* newNode = createNode(value);
    struct Node* temp = *headRef;
    for (int i = 1; i < position - 1 && temp != NULL; i++) {
        temp = temp->next;
    }
    if (temp == NULL) {
        printf("Position out of bounds\n");
        return;
    }
    newNode->next = temp->next;
    temp->next = newNode;
}

// Delete beginning
void deleteBeginning(struct Node** headRef) {
    if (*headRef == NULL) return;
    struct Node* temp = *headRef;
    *headRef = (*headRef)->next;
    free(temp);
}

// Delete end
void deleteEnd(struct Node** headRef) {
    if (*headRef == NULL) return;
    if ((*headRef)->next == NULL) {
        free(*headRef);
        *headRef = NULL;
        return;
    }
    struct Node* temp = *headRef;
    while (temp->next->next != NULL) {
        temp = temp->next;
    }
    free(temp->next);
    temp->next = NULL;
}

// Delete at position
void deleteAtPosition(struct Node** headRef, int position) {
    if (*headRef == NULL) return;
    if (position == 1) {
        deleteBeginning(headRef);
        return;
    }
    struct Node* temp = *headRef;
    for (int i = 1; i < position - 1 && temp != NULL; i++) {
        temp = temp->next;
    }
    if (temp == NULL || temp->next == NULL) {
        printf("Position out of bounds\n");
        return;
    }
    struct Node* target = temp->next;
    temp->next = target->next;
    free(target);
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

    deleteBeginning(&head);
    printList(head);

    deleteEnd(&head);
    printList(head);

    deleteAtPosition(&head, 2);
    printList(head);

    return 0;
}
```

---

##  Summary
- Insertion and deletion require careful pointer manipulation.  
- Always handle edge cases (empty list, single node).  
- Use ASCII diagrams to visualize node connections.  
- Free memory after deletion to avoid leaks.  

---

