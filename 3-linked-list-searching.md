
# Lesson 3: Linked List  Searching Operations  
*(File: 3-linked-list-searching.md)*

---

##  Introduction
Searching in a **singly linked list** means finding whether a given value exists in the list.  
We usually perform **linear search** because linked lists do not allow direct indexing like arrays.

---

##  Types of Searching
1. **Search by Value**  Find if a particular data element exists.  
2. **Search by Position (Index)**  Retrieve the data at a specific position.  

---

##  General Algorithm: Search by Value
```
Begin
    Set temp = head
    While temp != NULL
        If temp->data == key
            Report "Found"
            Exit
        Else
            temp = temp->next
    End While
    Report "Not Found"
End
```

---

##  ASCII Visualization: Search by Value

### Example List
```
head -> +-------+---------+    +-------+---------+    +-------+---------+
        | Data: |   10    | -> | Data: |   20    | -> | Data: |   30    |
        | Next: |  addr2  |    | Next: |  addr3  |    | Next: |  NULL   |
        +-------+---------+    +-------+---------+    +-------+---------+
```

### Searching for 20
```
Step 1: temp points to 10  Not equal
Step 2: temp points to 20  Match found
Result: "Element 20 found at position 2"
```

### Searching for 40
```
Step 1: temp points to 10  Not equal
Step 2: temp points to 20  Not equal
Step 3: temp points to 30  Not equal
Step 4: temp = NULL  End of list
Result: "Element 40 not found"
```

---

##  General Algorithm: Search by Position
```
Begin
    Set temp = head
    Set index = 1
    While temp != NULL
        If index == position
            Report temp->data
            Exit
        Else
            temp = temp->next
            index++
    End While
    Report "Position out of bounds"
End
```

---

##  ASCII Visualization: Search by Position

### Example List
```
head -> [10] -> [20] -> [30] -> [40] -> NULL
```

### Searching at Position 3
```
Step 1: index=1  Node data=10
Step 2: index=2  Node data=20
Step 3: index=3  Node data=30  Match
Result: "Element at position 3 is 30"
```

### Searching at Position 6
```
Step 1: index=1  Node data=10
Step 2: index=2  Node data=20
Step 3: index=3  Node data=30
Step 4: index=4  Node data=40
Step 5: temp=NULL  End of list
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

// Search by value
int searchByValue(struct Node* head, int key) {
    int position = 1;
    struct Node* temp = head;
    while (temp != NULL) {
        if (temp->data == key) {
            return position; // Found
        }
        temp = temp->next;
        position++;
    }
    return -1; // Not found
}

// Search by position
int searchByPosition(struct Node* head, int pos) {
    int index = 1;
    struct Node* temp = head;
    while (temp != NULL) {
        if (index == pos) {
            return temp->data; // Found
        }
        temp = temp->next;
        index++;
    }
    return -1; // Position out of bounds
}

int main() {
    struct Node* head = NULL;
    head = createNode(10);
    head->next = createNode(20);
    head->next->next = createNode(30);
    head->next->next->next = createNode(40);

    printList(head);

    // Search by value
    int key = 20;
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
    int position = 3;
    int value = searchByPosition(head, position);
    if (value != -1)
        printf("Element at position %d is %d\n", position, value);
    else
        printf("Position %d out of bounds\n", position);

    position = 6;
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
- Searching in linked lists is **linear** (O(n)) because nodes are accessed sequentially.  
- **Search by value**  find if a data element exists.  
- **Search by position**  retrieve data at a given index.  
- ASCII diagrams help visualize traversal step by step.  
- C program demonstrates both search methods with examples.  

---

