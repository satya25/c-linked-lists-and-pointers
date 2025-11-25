
# Lesson 6: Circular Linked List  Searching Operations  
*(File: 6-circular-linked-list-searching.md)*

---

##  Introduction
Searching in a **circular linked list** means traversing the nodes to find either:
- A **value** (search by data).  
- A **position** (search by index).  

Unlike arrays, circular linked lists require traversal from `head` until we return back to `head` again.

---

##  Node Structure in C
```c
struct Node {
    int data;              // Data field
    struct Node* next;     // Pointer to next node
};
```

---

##  Search by Value

**Algorithm:**
```
Begin
    Set temp = head
    Do
        If temp->data == key
            Report "Found"
            Exit
        temp = temp->next
    While temp != head
    Report "Not Found"
End
```

**ASCII Diagram Example:**
```
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+    +-------+---------+

Searching for 20:
Step 1: temp points to 10  Not equal
Step 2: temp points to 20  Match found
Result: "Element 20 found at position 2"
```

Searching for 40:
```
Step 1: temp points to 10  Not equal
Step 2: temp points to 20  Not equal
Step 3: temp points to 30  Not equal
Step 4: temp returns to head  End
Result: "Element 40 not found"
```

---

##  Search by Position

**Algorithm:**
```
Begin
    Set temp = head
    Set index = 1
    Do
        If index == position
            Report temp->data
            Exit
        temp = temp->next
        index++
    While temp != head
    Report "Position out of bounds"
End
```

**ASCII Diagram Example:**
```
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   30    | -> | Data: |   40    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  head   |
        +-------+---------+    +-------+---------+    +-------+---------+

Searching at position 2:
Step 1: index=1  Node data=10
Step 2: index=2  Node data=30  Match
Result: "Element at position 2 is 30"
```

Searching at position 5:
```
Step 1: index=1  Node data=10
Step 2: index=2  Node data=30
Step 3: index=3  Node data=40
Step 4: temp returns to head  End
Result: "Position out of bounds"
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

// Search by value
int searchByValue(struct Node* head, int key) {
    if (head == NULL) return -1;
    struct Node* temp = head;
    int position = 1;
    do {
        if (temp->data == key) {
            return position;
        }
        temp = temp->next;
        position++;
    } while (temp != head);
    return -1; // Not found
}

// Search by position
int searchByPosition(struct Node* head, int pos) {
    if (head == NULL || pos <= 0) return -1;
    struct Node* temp = head;
    int index = 1;
    do {
        if (index == pos) {
            return temp->data;
        }
        temp = temp->next;
        index++;
    } while (temp != head);
    return -1; // Position out of bounds
}

int main() {
    struct Node* head = NULL;

    // Create circular list manually
    head = createNode(10);
    struct Node* second = createNode(30);
    struct Node* third = createNode(40);

    head->next = second;
    second->next = third;
    third->next = head; // circular link

    printList(head);

    // Search by value
    int key = 30;
    int pos = searchByValue(head, key);
    if (pos != -1)
        printf("Element %d found at position %d\n", key, pos);
    else
        printf("Element %d not found\n", key);

    key = 50;
    pos = searchByValue(head, key);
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

    position = 5;
    value = searchByPosition(head, position);
    if (value != -1)
        printf("Element at position %d is %d\n", position, value);
    else
        printf("Position %d out of bounds\n", position);

    return 0;
}
```

---

##  Summary
- Circular linked list searching requires traversal until we return to head.  
- **Search by value**  find if a data element exists.  
- **Search by position**  retrieve data at a given index.  
- ASCII diagrams show nodes with **Data** and **Next** fields, arrows, and head pointer.  
- C program demonstrates both search methods with edge case handling.  

---
