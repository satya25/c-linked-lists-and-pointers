
# Lesson 12: Applications of Linked Lists  Polynomial Manipulation (Addition)  
*(File: 12-linked-list-applications-polynomial-manipulation-addition.md)*

---

##  Introduction
Polynomials are mathematical expressions consisting of terms like:  
\[
P(x) = 5x^3 + 4x^2 + 2x + 1
\]

Each term has:
- **Coefficient** (e.g., 5, 4, 2, 1).  
- **Exponent** (e.g., 3, 2, 1, 0).  

Using **linked lists**, we can represent polynomials dynamically, allowing easy manipulation (addition, subtraction, multiplication).  
In this lesson, we focus on **polynomial addition** using linked lists.

---

##  Node Structure in C
```c
struct Node {
    int coeff;             // Coefficient
    int exp;               // Exponent
    struct Node* next;     // Pointer to next term
};
```

---

##  Representation of Polynomials
Each node represents one term.  
For example:  
\[
P(x) = 5x^3 + 4x^2 + 2x + 1
\]

**ASCII Diagram:**
```
head -> +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
        | Coeff:|   5     | Exp: 3  | -> | Coeff:|   4     | Exp: 2  | -> | Coeff:|   2     | Exp: 1  | -> | Coeff:|   1     | Exp: 0  |
        | Next: |  addr2  |         |    | Next: |  addr3  |         |    | Next: |  addr4  |         |    | Next: |  NULL   |         |
        +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+    +-------+---------+---------+
```

---

##  Polynomial Addition

### Example
\[
P1(x) = 5x^3 + 4x^2 + 2x + 1
\]  
\[
P2(x) = 3x^3 + 2x^2 + 7
\]

**Step-by-Step Addition:**
- Compare exponents term by term.  
- If exponents equal  add coefficients.  
- If exponents differ  copy the term with higher exponent.  

**ASCII Diagram:**
```
P1: head1 -> [5x^3] -> [4x^2] -> [2x^1] -> [1x^0]
P2: head2 -> [3x^3] -> [2x^2] -> [7x^0]

Result:
headR -> [8x^3] -> [6x^2] -> [2x^1] -> [8x^0]
```

---

##  Flowchart: Polynomial Addition
```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| Compare exponents       |
+-------------------------+
           |
           v
+-------------------------+
| If equal: add coeffs    |
+-------------------------+
           |
           v
+-------------------------+
| Else: copy higher exp   |
+-------------------------+
           |
           v
+-------------------------+
| Move to next term       |
+-------------------------+
           |
           v
+-------------------------+
| Repeat until lists end  |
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
    int coeff;
    int exp;
    struct Node* next;
};

// Create a new node
struct Node* createNode(int coeff, int exp) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->coeff = coeff;
    newNode->exp = exp;
    newNode->next = NULL;
    return newNode;
}

// Insert term at end
void insertTerm(struct Node** headRef, int coeff, int exp) {
    struct Node* newNode = createNode(coeff, exp);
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

// Print polynomial
void printPoly(struct Node* head) {
    struct Node* temp = head;
    while (temp != NULL) {
        printf("%dx^%d", temp->coeff, temp->exp);
        if (temp->next != NULL) printf(" + ");
        temp = temp->next;
    }
    printf("\n");
}

// Add two polynomials
struct Node* addPoly(struct Node* poly1, struct Node* poly2) {
    struct Node* result = NULL;
    struct Node* t1 = poly1;
    struct Node* t2 = poly2;

    while (t1 != NULL && t2 != NULL) {
        if (t1->exp == t2->exp) {
            insertTerm(&result, t1->coeff + t2->coeff, t1->exp);
            t1 = t1->next;
            t2 = t2->next;
        } else if (t1->exp > t2->exp) {
            insertTerm(&result, t1->coeff, t1->exp);
            t1 = t1->next;
        } else {
            insertTerm(&result, t2->coeff, t2->exp);
            t2 = t2->next;
        }
    }

    while (t1 != NULL) {
        insertTerm(&result, t1->coeff, t1->exp);
        t1 = t1->next;
    }

    while (t2 != NULL) {
        insertTerm(&result, t2->coeff, t2->exp);
        t2 = t2->next;
    }

    return result;
}

int main() {
    struct Node* poly1 = NULL;
    struct Node* poly2 = NULL;
    struct Node* result = NULL;

    // P1(x) = 5x^3 + 4x^2 + 2x^1 + 1
    insertTerm(&poly1, 5, 3);
    insertTerm(&poly1, 4, 2);
    insertTerm(&poly1, 2, 1);
    insertTerm(&poly1, 1, 0);

    // P2(x) = 3x^3 + 2x^2 + 7
    insertTerm(&poly2, 3, 3);
    insertTerm(&poly2, 2, 2);
    insertTerm(&poly2, 7, 0);

    printf("Polynomial 1: ");
    printPoly(poly1);

    printf("Polynomial 2: ");
    printPoly(poly2);

    result = addPoly(poly1, poly2);

    printf("Resultant Polynomial (Addition): ");
    printPoly(result);

    return 0;
}
```

---

##  Summary
- Polynomials can be represented using linked lists with **coefficients** and **exponents**.  
- Addition involves comparing exponents and combining coefficients.  
- ASCII diagrams show term-by-term addition.  
- Flowchart illustrates the algorithm.  
- C program demonstrates polynomial addition using linked lists.  

---

