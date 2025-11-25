
# Lesson 5: Circular Linked List  Deletion  
*(File: 5-circular-linked-list-deletion.md)*

---

##  Introduction
In a **circular linked list**, the last node points back to the head, forming a closed loop.  
Deletion operations must carefully update pointers to preserve this circular structure.

We will cover:
- Delete from beginning  
- Delete from end  
- Delete at a given position  

---

##  Node Structure in C
```c
struct Node {
    int data;              // Data field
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
   - Find last node.  
   - Set last->next = head->next.  
   - Free old head.  
   - Update head = head->next.  

**ASCII Diagram:**
```
Before:
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+    +-------+---------+

Delete beginning (remove 10):
last(30).next = head->next (20)
free(10)
head = [20]

After:
head -> +-------+---------+    +-------+---------+
        | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+
```

---

### 2. Delete from End
**Algorithm:**
1. If list is empty  no deletion.  
2. If only one node  free node, head = NULL.  
3. Else:  
   - Traverse to second last node.  
   - Set secondLast->next = head.  
   - Free last node.  

**ASCII Diagram:**
```
Before:
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+    +-------+---------+

Delete end (remove 30):
secondLast = [20]
secondLast->next = head (10)
free(30)

After:
head -> +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    |
        | Next: |  addr2  |    | Next: |  head   |
        +-------+---------+    +-------+---------+
```

---

### 3. Delete at Position (1-based index)
**Algorithm:**
1. If position == 1  delete beginning.  
2. Else:  
   - Traverse to (position-1)th node (prev).  
   - target = prev->next.  
   - prev->next = target->next.  
   - Free target.  

**ASCII Diagram (Delete at position 2):**
```
Before:
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+    +-------+---------+

Delete position 2 (remove 20):
prev = [10]
target = [20]
prev->next = target->next ([30])
free(20)

After:
head -> +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   30    |
        | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+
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

// Print circular list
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

// Delete from beginning
void deleteBeginning(struct Node** headRef) {
    if (*headRef == NULL) return;
    if ((*headRef)->next == *headRef) {
        free(*headRef);
        *headRef = NULL;
        return;
    }
    struct Node* last = *headRef;
    while (last->next != *headRef) {
        last = last->next;
    }
    struct Node* temp = *headRef;
    last->next = (*headRef)->next;
    *headRef = (*headRef)->next;
    free(temp);
}

// Delete from end
void deleteEnd(struct Node** headRef) {
    if (*headRef == NULL) return;
    if ((*headRef)->next == *headRef) {
        free(*headRef);
        *headRef = NULL;
        return;
    }
    struct Node* temp = *headRef;
    while (temp->next->next != *headRef) {
        temp = temp->next;
    }
    struct Node* last = temp->next;
    temp->next = *headRef;
    free(last);
}

// Delete at position
void deleteAtPosition(struct Node** headRef, int position) {
    if (*headRef == NULL || position <= 0) return;
    if (position == 1) {
        deleteBeginning(headRef);
        return;
    }
    struct Node* temp = *headRef;
    int index = 1;
    while (index < position - 1 && temp->next != *headRef) {
        temp = temp->next;
        index++;
    }
    if (temp->next == *headRef) {
        printf("Position out of bounds\n");
        return;
    }
    struct Node* target = temp->next;
    temp->next = target->next;
    free(target);
}

int main() {
    struct Node* head = NULL;

    // Create circular list manually
    head = createNode(10);
    head->next = head; // single node circular

    // Insert more nodes manually
    struct Node* second = createNode(20);
    struct Node* third = createNode(30);
    second->next = third;
    third->next = head;
    head->next = second;

    printList(head);

    // Delete beginning
    deleteBeginning(&head);
    printList(head);

    // Delete end
    deleteEnd(&head);
    printList(head);

    // Delete at position
    deleteAtPosition(&head, 2);
    printList(head);

    return 0;
}
```

---

##  Summary
- Circular linked list deletion requires pointer updates to maintain the loop.  
- Cases: delete beginning, delete end, delete at position.  
- ASCII diagrams show nodes with **Data** and **Next** fields, arrows, and head pointer.  
- C program demonstrates all deletion operations with edge case handling.  

---

