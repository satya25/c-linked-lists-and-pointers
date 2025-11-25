```markdown
# Lesson 13: Sparse Matrices  Representation Using Linked Lists  
*(File: 13-sparse-matrices-representation.md)*

---

##  Introduction
A **sparse matrix** is a matrix in which most of the elements are zero.  
Storing all elements (including zeros) wastes memory.  
Instead, we store only the **non-zero elements** along with their positions.

---

##  Why Sparse Matrix Representation?
- Saves memory by storing only non-zero values.  
- Efficient for mathematical operations (addition, multiplication).  
- Commonly used in scientific computing, graph algorithms, and machine learning.

---

##  Representation Methods
1. **Array of Triplets**  Each entry stores `(row, column, value)`.  
2. **Linked List Representation**  Each node stores `(row, column, value)` and pointer to next node.  

We focus on **linked list representation**.

---

##  Node Structure in C
```c
struct Node {
    int row;               // Row index
    int col;               // Column index
    int value;             // Non-zero value
    struct Node* next;     // Pointer to next node
};
```

---

##  Example Sparse Matrix
Matrix:
```
0  0  3  0
0  0  0  4
0  5  0  0
0  0  0  0
```

**ASCII Diagram Representation:**
```
head -> +-------+---------+---------+---------+    +-------+---------+---------+---------+    +-------+---------+---------+---------+
        | Row:0 | Col:2   | Value:3 | Next:addr2 -> | Row:1 | Col:3   | Value:4 | Next:addr3 -> | Row:2 | Col:1   | Value:5 | Next:NULL
        +-------+---------+---------+---------+    +-------+---------+---------+---------+    +-------+---------+---------+---------+
```

This linked list stores only **3 non-zero elements** instead of all 16 entries.

---

##  Flowchart: Sparse Matrix Insertion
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
| Store row, col, value   |
+-------------------------+
           |
           v
+-------------------------+
| If list empty           |
| head = newNode          |
+-------------------------+
           |
           v
+-------------------------+
| Else traverse to end    |
| last->next = newNode    |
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
    int row;
    int col;
    int value;
    struct Node* next;
};

// Create a new node
struct Node* createNode(int row, int col, int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->row = row;
    newNode->col = col;
    newNode->value = value;
    newNode->next = NULL;
    return newNode;
}

// Insert non-zero element
void insertElement(struct Node** headRef, int row, int col, int value) {
    struct Node* newNode = createNode(row, col, value);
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

// Print sparse matrix representation
void printSparse(struct Node* head) {
    struct Node* temp = head;
    printf("Sparse Matrix Representation (row, col, value):\n");
    while (temp != NULL) {
        printf("(%d, %d, %d)\n", temp->row, temp->col, temp->value);
        temp = temp->next;
    }
}

int main() {
    struct Node* head = NULL;

    // Example matrix:
    // 0 0 3 0
    // 0 0 0 4
    // 0 5 0 0
    // 0 0 0 0

    insertElement(&head, 0, 2, 3);
    insertElement(&head, 1, 3, 4);
    insertElement(&head, 2, 1, 5);

    printSparse(head);

    return 0;
}
```

**Output:**
```
Sparse Matrix Representation (row, col, value):
(0, 2, 3)
(1, 3, 4)
(2, 1, 5)
```

---

##  Summary
- Sparse matrices save memory by storing only non-zero values.  
- Linked list representation uses nodes with `(row, col, value)`.  
- ASCII diagrams show how nodes store positions and values.  
- Flowchart illustrates insertion logic.  
- C program demonstrates sparse matrix representation with linked lists.  

---

