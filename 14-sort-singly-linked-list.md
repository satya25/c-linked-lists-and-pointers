
# Lesson 14: Sort a Singly Linked List  
*(File: 14-sort-singly-linked-list.md)*

---

## Introduction
Sorting a singly linked list means arranging the nodes in ascending or descending order based on their data values.  
Unlike arrays, linked lists do not allow random access, so sorting requires traversal and pointer manipulation.

Common approaches:
- Bubble Sort (simple, but less efficient).  
- Merge Sort (efficient, commonly used for linked lists).  

Here we demonstrate **Bubble Sort** for clarity.

---

## Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

## Algorithm (Bubble Sort for Linked List)
1. Set `swapped = true`.  
2. While `swapped == true`:  
   - Set `swapped = false`.  
   - Traverse list from head.  
   - Compare current node with next node.  
   - If current->data > next->data  swap values, set `swapped = true`.  
3. Repeat until no swaps occur.  

---

## ASCII Diagram Example

### Before Sorting
```
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   30    | Next:addr2 -> | Data: |   10    | Next:addr3 -> | Data: |   20    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

### After Sorting (Ascending)
```
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Data: |   10    | Next:addr2 -> | Data: |   20    | Next:addr3 -> | Data: |   30    | Next:NULL
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

## Flowchart: Bubble Sort for Linked List
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| swapped = true          |
+-------------------------+
           |
           v
+-------------------------+
| While swapped == true   |
+-------------------------+
           |
           v
+-------------------------+
| swapped = false         |
+-------------------------+
           |
           v
+-------------------------+
| Traverse list           |
+-------------------------+
           |
           v
+-------------------------+
| If current->data > next |
| swap values, swapped=1  |
+-------------------------+
           |
           v
+-------------------------+
| Repeat until no swaps   |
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
    printf("List: ");
    while (temp != NULL) {
        printf("[%d] -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}

// Sort list using bubble sort
void sortList(struct Node* head) {
    if (head == NULL) return;
    int swapped;
    struct Node* ptr1;
    struct Node* lptr = NULL;

    do {
        swapped = 0;
        ptr1 = head;

        while (ptr1->next != lptr) {
            if (ptr1->data > ptr1->next->data) {
                int temp = ptr1->data;
                ptr1->data = ptr1->next->data;
                ptr1->next->data = temp;
                swapped = 1;
            }
            ptr1 = ptr1->next;
        }
        lptr = ptr1;
    } while (swapped);
}

int main() {
    struct Node* head = NULL;

    insertEnd(&head, 30);
    insertEnd(&head, 10);
    insertEnd(&head, 20);

    printf("Before Sorting:\n");
    printList(head);

    sortList(head);

    printf("After Sorting:\n");
    printList(head);

    return 0;
}
```

---

## Summary
- Sorting a singly linked list requires traversal and pointer manipulation.  
- Bubble Sort is simple but not efficient; Merge Sort is better for large lists.  
- ASCII diagrams illustrate before and after sorting clearly.  
- C program demonstrates bubble sort on a linked list.  

---

