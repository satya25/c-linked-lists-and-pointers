
# Lesson 4: Dynamic Memory Allocation in C (malloc, calloc, realloc, free)  
*(File: lesson-4-pointers-dynamic-memory-allocation.md)*

---

## Introduction
Dynamic memory allocation in C allows programmers to request memory at runtime rather than compile time.  
This is essential for handling variable-sized data structures such as arrays, linked lists, and strings.

The C Standard Library provides four key functions for dynamic memory management:
- `malloc()`  
- `calloc()`  
- `realloc()`  
- `free()`  

All are declared in `<stdlib.h>`.

---

## 1. malloc()

### Description
- Stands for **memory allocation**.  
- Allocates a block of memory of specified size (in bytes).  
- Returns a pointer to the beginning of the block.  
- Memory is **uninitialized** (contains garbage values).

### Syntax
```c
ptr = (castType*) malloc(size_in_bytes);
```

### Example
```c
#include <stdio.h>
#include <stdlib.h>

int main() {
    int *arr;
    int n = 5;

    arr = (int*) malloc(n * sizeof(int));

    if (arr == NULL) {
        printf("Memory not allocated.\n");
        return 1;
    }

    for (int i = 0; i < n; i++) {
        arr[i] = i + 1;
    }

    printf("Array elements using malloc:\n");
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }

    free(arr);
    return 0;
}
```

---

## 2. calloc()

### Description
- Stands for **contiguous allocation**.  
- Allocates memory for an array of elements.  
- Initializes all bytes to **zero**.  

### Syntax
```c
ptr = (castType*) calloc(num_elements, size_of_each_element);
```

### Example
```c
#include <stdio.h>
#include <stdlib.h>

int main() {
    int *arr;
    int n = 5;

    arr = (int*) calloc(n, sizeof(int));

    if (arr == NULL) {
        printf("Memory not allocated.\n");
        return 1;
    }

    printf("Array elements using calloc (initialized to 0):\n");
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }

    free(arr);
    return 0;
}
```

---

## 3. realloc()

### Description
- Stands for **re-allocation**.  
- Changes the size of previously allocated memory block.  
- Useful when you need to expand or shrink an array dynamically.  

### Syntax
```c
ptr = (castType*) realloc(ptr, new_size_in_bytes);
```

### Example
```c
#include <stdio.h>
#include <stdlib.h>

int main() {
    int *arr;
    int n = 5;

    arr = (int*) malloc(n * sizeof(int));
    for (int i = 0; i < n; i++) {
        arr[i] = i + 1;
    }

    // Increase size to 10
    arr = (int*) realloc(arr, 10 * sizeof(int));

    for (int i = n; i < 10; i++) {
        arr[i] = i + 1;
    }

    printf("Array elements after realloc:\n");
    for (int i = 0; i < 10; i++) {
        printf("%d ", arr[i]);
    }

    free(arr);
    return 0;
}
```

---

## 4. free()

### Description
- Used to **deallocate memory** previously allocated by `malloc`, `calloc`, or `realloc`.  
- Prevents memory leaks.  

### Syntax
```c
free(ptr);
```

### Example
```c
#include <stdio.h>
#include <stdlib.h>

int main() {
    int *arr = (int*) malloc(5 * sizeof(int));

    if (arr == NULL) {
        printf("Memory not allocated.\n");
        return 1;
    }

    for (int i = 0; i < 5; i++) {
        arr[i] = i + 1;
    }

    printf("Array before free:\n");
    for (int i = 0; i < 5; i++) {
        printf("%d ", arr[i]);
    }

    free(arr);  // Memory released

    return 0;
}
```

---

## Flowchart: Dynamic Memory Allocation Functions
```
+--------------------------------+
|             Start              |
+--------------------------------+
             |
             v
+--------------------------------+
| Use malloc/calloc to allocate  |
| memory at runtime              |
+--------------------------------+
             |
             v
+--------------------------------+
| If more memory needed          |
| use realloc to resize          |
+--------------------------------+
             |
             v
+--------------------------------+
| Use allocated memory           |
+--------------------------------+
             |
             v
+--------------------------------+
| When done, call free to        |
| release memory                 |
+--------------------------------+
             |
             v
+--------------------------------+
|             End                |
+--------------------------------+
```

---

## Summary
- `malloc()` → allocates uninitialized memory.  
- `calloc()` → allocates and initializes memory to zero.  
- `realloc()` → resizes previously allocated memory.  
- `free()` → releases allocated memory.  
- Proper use of these functions ensures efficient memory management and prevents leaks.  

--- 
