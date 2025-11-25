# Lesson 2: Pointers to Char and Strings in C

## What is a Character Pointer?
A character pointer (`char *`) in C is a pointer that points to a character variable or the first character of a character array (string). It is commonly used for string manipulation.

## Strings in C
- **Strings in C** are essentially arrays of characters ending with a null terminator `'\0'`.
- For example:  
  ```
  char str[] = "Hello";
  ```
  Here, `str` is a character array of size 6 (including `'\0'`).

## Relationship Between `char array[]` and `char *ptr`
- The name of the array (`str`) acts as a pointer to the first element, so:
  ```
  char *ptr = str;       // ptr points to the first character of str
  char *ptr2 = &str;  // equivalent to the above
  ```
- A pointer to a string points to its first character and can be traversed by incrementing the pointer.

## Key Characteristics
- `str` and `ptr` can often be used interchangeably for reading characters.
- Modifying characters through the pointer modifies the original array.
- Strings created as literals with `char *ptr = "Hello";` point to read-only memory and should not be modified.

## Code Examples

### Example 1: Character pointer pointing to a char variable and string literal
```
#include <stdio.h>
int main() {
    char ch = 'A';
    char *ptr_ch = &ch;
    char *ptr_str = "Hello World";

    printf("Character: %c\n", *ptr_ch);
    printf("String: %s\n", ptr_str);

    return 0;
}
```

### Example 2: Using pointer to traverse a character array (string)
```
#include <stdio.h>
int main() {
    char str[] = "Hello";
    char *ptr = str;  // Pointer to first character

    while (*ptr != '\0') {        // Loop until null terminator
        printf("%c ", *ptr);
        ptr++;                    // Move to next character
    }
    printf("\n");

    return 0;
}
```

Here is the flow chart presenting the execuation of code step-wise:

```
+------------------------------+
|           Start              |
+------------------------------+
             |
             v
+------------------------------+
| Initialize char array:        |
| char str[] = "Hello";         |
+------------------------------+
             |
             v
+------------------------------+
| Set pointer to first char:    |
| char *ptr = str;              |
+------------------------------+
             |
             v
+------------------------------+
| Is *ptr != '\0'?              |
| (Current char not null)       |
+------------------------------+
       |          |
     Yes          No
      |            |
      v            v
+----------------+  +---------------------+
| Print *ptr     |  | Print newline       |
+----------------+  +---------------------+
       |                |
       v                v
+----------------+  +---------------------+
| Increment ptr  |  |       End           |
| ptr++          |  +---------------------+
+----------------+
       |
       v
(loop back to check *ptr != '\0')


//	Description:
//	
//	Initialize a string and a pointer to its first character.
//	
//	Use a loop to check if the current character pointed by ptr is not the null terminator.
//	
//	If true, print the character, increment the pointer to the next character.
//	
//	Repeat until the null terminator is reached, then print newline and exit.

```

### Example 3: Modifying characters using a pointer
```
#include <stdio.h>
int main() {
    char str[] = "Hello";
    char *ptr = str;
    ptr[1] = 'a';  // Changes 'e' to 'a', str is now "Hallo"
    
    printf("Modified string: %s\n", str);
    return 0;
} 
```

Here comes the flow-chart description for above code snippet.

```
+----------------------------+
|          Start             |
+----------------------------+
            |
            v
+----------------------------+
| Initialize char array:     |
| char str[] = "Hello";      |
+----------------------------+
            |
            v
+----------------------------+
| Set pointer to first char: |
| char *ptr = str;           |
+----------------------------+
            |
            v
+----------------------------+
| Modify character at index 1|
| ptr[1] = 'a';              |
+----------------------------+
            |
            v
+----------------------------+
| Print modified string:     |
| printf("%s", str);         |
+----------------------------+
            |
            v
+----------------------------+
|            End             |
+----------------------------+
 
//	Summary
//
//	Use *ptr (dereferencing) to modify the value pointed to by a pointer.
//	
//	Assigning a char directly to a pointer variable (e.g. ptr = 'a';) is invalid and doesn't change the pointed data.
//	
//	Arrays and pointers are related, but pointer variables store memory addresses, not single character values.
```
---

Understanding this relationship between `char[]` and `char*` is essential for manipulating strings in C, which is foundational before exploring data structures like linked lists.

 
This content explains the nuances of character pointers, their use with strings, and how they relate to character arrays, illustrated with clean examples.```
 