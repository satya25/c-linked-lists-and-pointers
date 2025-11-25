
# Lesson 11: Applications of Linked Lists  Maintaining a Directory of Names  
*(File: 11-linked-list-applications-dir-names.md)*

---

##  Introduction
A **directory of names** can be efficiently maintained using a linked list.  
Each node stores:
- A **name** (string).  
- A **pointer** to the next node.  

This allows dynamic addition, deletion, and searching of names without worrying about fixed memory size (like arrays).

---

##  Node Structure in C
```c
struct Node {
    char name[50];         // Name field
    struct Node* next;     // Pointer to next node
};
```

---

##  Operations on Directory

### 1. Insert a Name
**Algorithm:**
1. Create a new node.  
2. Copy the name into newNode->name.  
3. Insert at end (or beginning, depending on design).  

**ASCII Diagram (Insert at End):**
```
Before:
head -> +-------+----------------+---------+
        | Name: | "Alice"        | Next:addr2 -> NULL
        +-------+----------------+---------+

Insert "Bob":

After:
head -> +-------+----------------+---------+    +-------+----------------+---------+
        | Name: | "Alice"        | Next:addr2 -> | Name: | "Bob"         | Next:NULL
        +-------+----------------+---------+    +-------+----------------+---------+
```

---

### 2. Delete a Name
**Algorithm:**
1. Traverse list until node->name matches target.  
2. Adjust pointers: prev->next = target->next.  
3. Free target node.  

**ASCII Diagram (Delete "Bob"):**
```
Before:
head -> +-------+----------------+---------+    +-------+----------------+---------+
        | Name: | "Alice"        | Next:addr2 -> | Name: | "Bob"         | Next:NULL
        +-------+----------------+---------+    +-------+----------------+---------+

Delete "Bob":

After:
head -> +-------+----------------+---------+
        | Name: | "Alice"        | Next:NULL
        +-------+----------------+---------+
```

---

### 3. Search for a Name
**Algorithm:**
```
Begin
    temp = head
    While temp != NULL
        If strcmp(temp->name, key) == 0
            Report "Found"
            Exit
        temp = temp->next
    End While
    Report "Not Found"
End
```

**ASCII Diagram (Search "Alice"):**
```
head -> +-------+----------------+---------+    +-------+----------------+---------+
        | Name: | "Alice"        | Next:addr2 -> | Name: | "Charlie"     | Next:NULL
        +-------+----------------+---------+    +-------+----------------+---------+

Searching for "Alice":
Step 1: temp points to "Alice"  Match found
Result: "Alice found in directory"
```

---

##  Flowchart: Insert Name into Directory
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
| Copy name into node     |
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
#include <string.h>

struct Node {
    char name[50];
    struct Node* next;
};

struct Node* head = NULL;

// Create a new node
struct Node* createNode(char* name) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    strcpy(newNode->name, name);
    newNode->next = NULL;
    return newNode;
}

// Insert at end
void insertName(char* name) {
    struct Node* newNode = createNode(name);
    if (head == NULL) {
        head = newNode;
        return;
    }
    struct Node* temp = head;
    while (temp->next != NULL) {
        temp = temp->next;
    }
    temp->next = newNode;
    printf("Inserted: %s\n", name);
}

// Delete a name
void deleteName(char* name) {
    if (head == NULL) {
        printf("Directory is empty\n");
        return;
    }
    struct Node* temp = head;
    struct Node* prev = NULL;
    while (temp != NULL && strcmp(temp->name, name) != 0) {
        prev = temp;
        temp = temp->next;
    }
    if (temp == NULL) {
        printf("Name %s not found\n", name);
        return;
    }
    if (prev == NULL) {
        head = temp->next;
    } else {
        prev->next = temp->next;
    }
    free(temp);
    printf("Deleted: %s\n", name);
}

// Search for a name
void searchName(char* name) {
    struct Node* temp = head;
    int position = 1;
    while (temp != NULL) {
        if (strcmp(temp->name, name) == 0) {
            printf("Name %s found at position %d\n", name, position);
            return;
        }
        temp = temp->next;
        position++;
    }
    printf("Name %s not found\n", name);
}

// Print directory
void printDirectory() {
    struct Node* temp = head;
    printf("Directory: ");
    while (temp != NULL) {
        printf("[%s] -> ", temp->name);
        temp = temp->next;
    }
    printf("NULL\n");
}

int main() {
    insertName("Alice");
    insertName("Bob");
    insertName("Charlie");
    printDirectory();

    searchName("Bob");
    searchName("David");

    deleteName("Bob");
    printDirectory();

    deleteName("Alice");
    printDirectory();

    return 0;
}
```

---

##  Summary
- Linked lists can maintain a **directory of names** dynamically.  
- Operations: **Insert, Delete, Search**.  
- ASCII diagrams show nodes with **Name** and **Next** fields.  
- Flowchart illustrates insertion logic.  
- C program demonstrates directory management with linked list.  

---
