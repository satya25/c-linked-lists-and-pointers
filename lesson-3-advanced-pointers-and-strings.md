# Lesson 3: Advanced Pointers and Strings
 
---

## 1. Pointers to Pointers (Double Pointers)

### What is a Pointer to a Pointer?
A pointer to a pointer is a variable that stores the address of another pointer, which in turn points to a data value.

### Declaration and Usage
```
int a = 10;
int *ptr = &a;       // Pointer to int
int **dptr = &ptr;   // Pointer to pointer to int
```

### How it Works
- `ptr` holds the address of variable `a`.
- `dptr` holds the address of pointer `ptr`.
- To access the value of `a` through `dptr`:
  ```
  printf("%d\n", **dptr);  // Outputs 10
  ```
- Dereferencing `dptr` once (`*dptr`) gives `ptr`.
- Dereferencing twice (`**dptr`) gives the value of `a`.

### Example Program
```
#include <stdio.h>

int main() {
    int a = 10;
    int *ptr = &a;
    int **dptr = &ptr;

    printf("Value of a = %d\n", a);            // 10
    printf("Value via ptr = %d\n", *ptr);      // 10
    printf("Value via dptr = %d\n", **dptr);   // 10

    **dptr = 20;  // Modify a value using double pointer

    printf("Modified value of a = %d\n", a);   // 20
    return 0;
}
```

---

## 2. Array of Strings and Pointers

### Representing Strings as Arrays and Pointers
- A string in C is an array of characters terminated by the null character `\0`.
- An array of strings is an array of character pointers (`char *array[]`).

### Declaration Example
```
char *colors[] = {"Red", "Green", "Blue"};
```

### Understanding the Structure
- `colors` is an array of pointers.
- Each element points to the first character of a string literal.

### Example Program Accessing Elements in Array of Pointers to Strings
```
#include <stdio.h>

int main() {
    // Declare an array of pointers to string literals
    char *colors[] = {"Red", "Green", "Blue"};

    // Print the first string in the array
    printf("%s\n", colors[0]);  // Output: Red

    // Print the third character of the second string (index 2 of "Green")
    printf("%c\n", colors[1][2]);  // Output: e

    return 0;
} 

/*
Explanation:

	colors is an array of char pointers, each pointing to a string literal.

	colors[0] accesses the first string "Red".

	colors[1][2] accesses the character at index 2 of the second string "Green", which is 'e'.

	Correct usage always requires indexing the array to access strings or characters.
*/
```

This code correctly demonstrates accessing strings and individual characters in an array of string pointers in C.
 

### Example Program
```
#include <stdio.h>

int main() {
    char *colors[] = {"Red", "Green", "Blue"};
    int n = sizeof(colors) / sizeof(colors);

    for (int i = 0; i < n; i++) {
        printf("Color %d: %s\n", i+1, colors[i]);
    }
    return 0;
}
```

### Notes
- `char **ptr` can be used to iterate over an array of strings.
- Useful for lists of strings such as command line arguments (`argv`).


---

```
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main() {
    // Number of strings
    int n = 3;

    // Allocate memory for an array of char pointers
    char **colors = (char **)malloc(n * sizeof(char *));

    // Allocate memory for each string and copy string literals using strcpy
    colors[0] = (char *)malloc(4 * sizeof(char));  // "Red" + '\0'
    strcpy(colors[0], "Red");

    colors[1] = (char *)malloc(6 * sizeof(char));  // "Green" + '\0'
    strcpy(colors[1], "Green");

    colors[2] = (char *)malloc(5 * sizeof(char));  // "Blue" + '\0'
    strcpy(colors[2], "Blue");

    // Print all strings
    for (int i = 0; i < n; i++) {
        printf("Color %d: %s\n", i + 1, colors[i]);
    }

    // Free allocated memory
    for (int i = 0; i < n; i++) {
        free(colors[i]);
    }
    free(colors);

    return 0;
}
```

###	Flowchart: Dynamic Allocation of Array of Strings with strcpy

+--------------------------------+
|             Start              |
+--------------------------------+
             |
             v
+--------------------------------+
| Set number of strings (n = 3) |
+--------------------------------+
             |
             v
+--------------------------------+
| Allocate memory for array of   |
| string pointers (colors)       |
+--------------------------------+
             |
             v
+--------------------------------+
| Loop i from 0 to n-1           |
|   Allocate memory for colors[i]|
|   Copy string literal to colors[i] using strcpy |
+--------------------------------+
             |
             v
+--------------------------------+
| Loop i from 0 to n-1           |
|   Print colors[i]              |
+--------------------------------+
             |
             v
+--------------------------------+
| Loop i from 0 to n-1           |
|   Free memory allocated to colors[i] |
+--------------------------------+
             |
             v
+--------------------------------+
| Free memory allocated to colors |
+--------------------------------+
             |
             v
+--------------------------------+
|             End                |
+--------------------------------+


---

## Summary
- Pointer to pointer provides an extra level of indirection, useful for modifying pointers and working with dynamic multi-level data structures.
- Array of strings is an array of character pointers, efficient for handling collections of strings.
- Mastery of these concepts is essential for advanced C programming, especially when working with complex data and APIs.
 