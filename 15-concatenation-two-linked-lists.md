
# Lesson 15: Concatenation of Two Singly Linked Lists  
*(File: 15-concatenation-two-linked-lists.md)*

---

## Introduction
Concatenation of two singly linked lists means joining the second list at the end of the first list.  
This operation requires updating the `next` pointer of the last node of the first list to point to the head of the second list.

---

## Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

## Algorithm
1. If first list is empty  result is the second list.  
2. If second list is empty  result is the first list.  
3. Traverse the first list until the last node.  
4. Set last->next = head2.  
5. Now both lists are joined into one.  

---

## ASCII Diagram Example

### Before Concatenation
```
List 1:
head1 -> +-------+---------+---------+    +-------+---------+---------+
         | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:NULL
         +-------+---------+---------+    +-------+---------+---------+

List 2:
head2 -> +-------+---------+---------+    +-------+---------+---------+
         | Data: |   30    | Next:addr4 -> | Data: |   40    | Next:NULL
         +-------+---------+---------+    +-------+---------+---------+
```

### After Concatenation
```
head1 -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
         | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:addr3 -> | Data: |   30    | Next:addr4 -> | Data: |   40    | Next:NULL
         +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

## Flowchart: Concatenation of Two Lists
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| If head1 == NULL        |
| return head2            |
+-------------------------+
           |
           v
+-------------------------+
| Traverse list1 to end   |
+-------------------------+
           |
           v
+-------------------------+
| last->next = head2      |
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

// Concatenate two lists
struct Node* concatenate(struct Node* head1, struct Node* head2) {
    if (head1 == NULL) return head2;
    if (head2 == NULL) return head1;

    struct Node* temp = head1;
    while (temp->next != NULL) {
        temp = temp->next;
    }
    temp->next = head2;
    return head1;
}

int main() {
    struct Node* head1 = NULL;
    struct Node* head2 = NULL;

    // Create first list: 10 -> 20
    insertEnd(&head1, 10);
    insertEnd(&head1, 20);

    // Create second list: 30 -> 40
    insertEnd(&head2, 30);
    insertEnd(&head2, 40);

    printf("List 1: ");
    printList(head1);

    printf("List 2: ");
    printList(head2);

    // Concatenate
    head1 = concatenate(head1, head2);

    printf("After Concatenation: ");
    printList(head1);

    return 0;
}
```

---

## Summary
- Concatenation joins two linked lists into one.  
- Requires updating the `next` pointer of the last node of the first list.  
- ASCII diagrams illustrate before and after concatenation.  
- Flowchart shows the logic clearly.  
- C program demonstrates concatenation of two singly linked lists.  

--- 