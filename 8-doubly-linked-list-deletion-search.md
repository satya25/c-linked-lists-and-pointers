```markdown
# Lesson 8: Doubly Linked List  Deletion and Searching  
*(File: 8-doubly-linked-list-deletion-search.md)*

---

##  Introduction
A **doubly linked list (DLL)** allows traversal in both directions because each node contains:
- **Data**  the actual value.  
- **Prev pointer**  address of the previous node.  
- **Next pointer**  address of the next node.  

In this lesson, we focus on:
- Deletion operations (beginning, end, position).  
- Searching operations (by value, by position).  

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

##  Deletion Operations

### 1. Delete from Beginning
**Algorithm:**
1. If list is empty  no deletion.  
2. If only one node  free node, head = NULL.  
3. Else:  
   - temp = head.  
   - head = head->next.  
   - head->prev = NULL.  
   - free(temp).  

**ASCII Diagram:**
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    | Prev:addr1| Next:addr3 -> | Data: |   30    |
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+

Delete beginning (remove 10):

After:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   20    | Prev:NULL| Next:addr3 -> | Data: |   30    |
        +-------+---------+---------+    +-------+---------+---------+
```

---

### 2. Delete from End
**Algorithm:**
1. If list is empty  no deletion.  
2. If only one node  free node, head = NULL.  
3. Else:  
   - Traverse to last node.  
   - prev = last->prev.  
   - prev->next = NULL.  
   - free(last).  

**ASCII Diagram:**
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    | Prev:addr1| Next:addr3 -> | Data: |   30    |
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+

Delete end (remove 30):

After:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    |
        +-------+---------+---------+    +-------+---------+---------+
```

---

### 3. Delete at Position
**Algorithm:**
1. If position == 1  delete beginning.  
2. Else traverse to (position)th node.  
3. prev = target->prev; next = target->next.  
4. prev->next = next; if next != NULL  next->prev = prev.  
5. free(target).  

**ASCII Diagram (Delete at position 2):**
```
Before:
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    | Prev:addr1| Next:addr3 -> | Data: |   30    |
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+

Delete position 2 (remove 20):

After:
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr3 -> | Data: |   30    |
        +-------+---------+---------+    +-------+---------+---------+
```

---

##  Searching Operations

### 1. Search by Value
**Algorithm:**
```
Begin
    temp = head
    position = 1
    While temp != NULL
        If temp->data == key
            Report "Found at position"
            Exit
        temp = temp->next
        position++
    End While
    Report "Not Found"
End
```

**ASCII Diagram Example:**
```
head -> +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    |
        +-------+---------+---------+    +-------+---------+---------+

Searching for 20:
Step 1: temp points to 10  Not equal
Step 2: temp points to 20  Match found
Result: "Element 20 found at position 2"
```

---

### 2. Search by Position
**Algorithm:**
```
Begin
    temp = head
    index = 1
    While temp != NULL
        If index == position
            Report temp->data
            Exit
        temp = temp->next
        index++
    End While
    Report "Position out of bounds"
End
```

**ASCII Diagram Example:**
```
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Prev:NULL| Next:addr2 -> | Data: |   20    | Prev:addr1| Next:addr3 -> | Data: |   30    |
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+

Searching at position 3:
Step 1: index=1  Node data=10
Step 2: index=2  Node data=20
Step 3: index=3  Node data=30  Match
Result: "Element at position 3 is 30"
 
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

// Insert at end (helper for demo)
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

// Delete beginning
void deleteBeginning(struct Node** headRef) {
    if (*headRef == NULL) return;
    struct Node* temp = *headRef;
    *headRef = temp->next;
    if (*headRef != NULL) {
        (*headRef)->prev = NULL;
    }
    free(temp);
}

// Delete end
void deleteEnd(struct Node** headRef) {
    if (*headRef == NULL) return;
    struct Node* temp = *headRef;
    while (temp->next != NULL) {
        temp = temp->next;
    }
    if (temp->prev != NULL) {
        temp->prev->next = NULL;
    } else {
        *headRef = NULL;
    }
    free(temp);
}

// Delete at position
void deleteAtPosition(struct Node** headRef, int position) {
    if (*headRef == NULL || position <= 0) return;
    struct Node* temp = *headRef;
    int index = 1;
    while (index < position && temp != NULL) {
        temp = temp->next;
        index++;
    }
    if (temp == NULL) {
        printf("Position out of bounds\n");
        return;
    }
    if (temp->prev != NULL) {
        temp->prev->next = temp->next;
    } else {
        *headRef = temp->next;
    }
    if (temp->next != NULL) {
        temp->next->prev = temp->prev;
    }
    free(temp);
}

// Search by value
int searchByValue(struct Node* head, int key) {
    int position = 1;
    struct Node* temp = head;
    while (temp != NULL) {
        if (temp->data == key) {
            return position;
        }
        temp = temp->next;
        position++;
    }
    return -1;
}

// Search by position
int searchByPosition(struct Node* head, int pos) {
    int index = 1;
    struct Node* temp = head;
    while (temp != NULL) {
        if (index == pos) {
            return temp->data;
        }
        temp = temp->next;
        index++;
    }
    return -1;
}

int main() {
    struct Node* head = NULL;

    // Create DLL with sample nodes
    insertAtEnd(&head, 10);
    insertAtEnd(&head, 20);
    insertAtEnd(&head, 30);
    printList(head);

    // Delete beginning
    printf("Deleting beginning...\n");
    deleteBeginning(&head);
    printList(head);

    // Delete end
    printf("Deleting end...\n");
    deleteEnd(&head);
    printList(head);

    // Delete at position
    printf("Deleting at position 1...\n");
    deleteAtPosition(&head, 1);
    printList(head);

    // Rebuild list for searching demo
    insertAtEnd(&head, 40);
    insertAtEnd(&head, 50);
    insertAtEnd(&head, 60);
    printList(head);

    // Search by value
    int key = 50;
    int pos = searchByValue(head, key);
    if (pos != -1)
        printf("Element %d found at position %d\n", key, pos);
    else
        printf("Element %d not found\n", key);

    // Search by position
    int position = 2;
    int value = searchByPosition(head, position);
    if (value != -1)
        printf("Element at position %d is %d\n", position, value);
    else
        printf("Position %d out of bounds\n", position);

    return 0;
}
```

---

##  Summary
- **Deletion**: Beginning, End, and Position operations update both `prev` and `next` pointers carefully.  
- **Searching**: By value (linear search) and by position (index-based traversal).  
- ASCII diagrams (with Data, Prev, Next fields) illustrate pointer updates clearly.  
- The C program demonstrates all deletion and searching operations with edge case handling.  

---
 