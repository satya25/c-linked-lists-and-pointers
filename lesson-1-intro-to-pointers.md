 
# Lesson 1: Basics of Pointers in C

## What is memory address?
 
When a variable is created in C, a memory address is assigned to the variable.

The memory address is the location of where the variable is stored on the computer.

When we assign a value to the variable, it is stored in this memory address.

To access it, use the reference operator (&), and the result represents where the variable is stored:

```
int mySalary = 5000;
printf("%p", &mySalary); // Outputs 0x7ffe5367e044

```

###	Important!!! 

The memory address is in hexadecimal form (0x..). You will probably not get the same result in your program, as this depends on where the variable is stored on your computer.

You should also note that &myAge is often called a "pointer". A pointer basically stores the memory address of a variable as its value. To print pointer values, we use the %p format specifier.

================================

## What is a Pointer?
A pointer is a variable that stores the memory address of another variable rather than the actual data. 
It "points to" the location where the data is stored in memory.
A pointer variable points to a data type (like int) of the same type, and is created with the * operator.

## Why Use Pointers?
- Directly access and manipulate memory.
- Efficient handling of arrays and dynamic data structures.
- Enable passing variables by reference to functions.

## Pointer Declaration and Initialization
To declare a pointer, specify the data type it points to followed by an asterisk (*) and the pointer name.

```
int *ptr;       // Pointer to an integer
float *fptr;    // Pointer to a float
char *cptr;     // Pointer to a character
```

To initialize a pointer, assign it the address of a variable using the address-of operator (`&`):

```
int var = 10;
int *ptr = &var;  // ptr now holds the address of var
```

## Accessing Data via Pointer (Dereferencing)
The dereference operator (`*`) accesses or modifies the value stored at the address the pointer is pointing to.

```
printf("%d\n", *ptr);  // Prints value of var (10)
*ptr = 20;             // Changes var to 20
printf("%d\n", var);   // Prints 20 
```

## Full example 1

```

/*************
Create a pointer variable with the name ptr, that points to an int 
variable (myAge). Note that the type of the pointer has to match the 
type of the variable you're working with (int in our example).

Use the & operator to store the memory address of the myAge 
variable, and assign it to the pointer.

Now, ptr holds the value of myAge's memory address.
*************/

int myAge = 24;     // An int variable
int* ptr = &myAge;  // A pointer variable, with the name ptr, that stores the address of myAge

// Output the value of myAge (24)
printf("%d\n", myAge);

// Output the memory address of myAge (0x7ffe5367e044)
printf("%p\n", &myAge);

// Output the memory address of myAge with the pointer (0x7ffe5367e044)
printf("%p\n", ptr);
```

## General Algorithm : Pointer Basics  
An algorithm representing basic pointer operations is described below:
	
	Begin
	
		Declare a variable and a pointer.

		Assign the address of the variable to the pointer.

		Access the variable's value through the pointer (dereference).

		Modify the variable's value through the pointer.

	End.

 
## Another Example Program: Pointer Basics
```
#include <stdio.h>

int main() {
    int x = 10;
    int *ptr = &x;

    printf("Address of x: %p\n", ptr);
    printf("Value of x using pointer: %d\n", *ptr);

    *ptr = 20;
    printf("Value of x after change via pointer: %d\n", x);

    return 0;
}
```

## Flowchart: Pointer Assignment and Dereferencing
Below is a flowchart illustrating the steps of pointer assignment and dereferencing in C. 
This visual examples the sequence and relationship between variables, pointers, and memory operations.

```
+-------------------------+
| Start                   |
+-------------------------+
           |
           v
+-------------------------+
| Declare a variable      |
| int x = 10;            |
+-------------------------+
           |
           v
+-------------------------+
| Declare a pointer       |
| int *ptr;              |
+-------------------------+
           |
           v
+-------------------------+
| Assign address of x     |
| ptr = &x;              |
+-------------------------+
           |
           v
+-------------------------+
| Dereference pointer     |
| printf("%d", *ptr);    |
+-------------------------+
           |
           v
+-------------------------+
| Change value via ptr    |
| *ptr = 20;             |
+-------------------------+
           |
           v
+-------------------------+
| End                     |
+-------------------------+

This flowchart visually breaks down the process:

Declaring variables and pointers,

Assigning addresses,

Accessing and modifying values using the pointer (dereferencing).
```


## Two different ways to create pointers in C:

There are two ways to declare pointer variables in C:

```
int* myNum;
int *myNum;
```

## What is Dereferencing in the world of pointers?

In the both previous examples , we used the pointer variable to get the memory 
address of a variable (used together with the & reference operator).

We can also get the value of the variable the pointer points to, by using 
the * operator (the dereference operator):


### Important!!!

Note that the * sign can be confusing here, as it does two different things in our code:

When used in declaration (int* ptr), it creates a pointer variable.

When not used in declaration, it act as a dereference operator. 


## Pointer Arithmetic
Pointers can be incremented or decremented to navigate through elements in an array:
- `ptr++` moves the pointer to the next element.
- `ptr--` moves it to the previous element.

Example:

```
int arr[] = {10, 20, 30};
int *ptr = arr;  // Points to arr

printf("%d\n", *ptr);   // 10
ptr++;
printf("%d\n", *ptr);   // 20 
```

## C Pointers and Arrays

We can use pointers to access arrays.

```
int myNumbers[4] = {25, 34, 43, 52, 61};
int i;

for (i = 0; i < 4; i++) {
	printf("%d\n", myNumbers[i]);
}
```

Instead of printing the value of each array element, let's print the memory address of each array element:

```
int myNumbers[4] = {25, 50, 75, 100};
int i;

for (i = 0; i < 4; i++) {
  printf("%p\n", &myNumbers[i]);
}

## example output:
0xAF0B8dF0
0xAF0B8dF4
0xAF0B8dF8
0xAF0B8dFc 
```

## Important!!!
Please note that the last number of each of the elements' memory address is 
different, with an addition of 4.

This is because the size of an int type is typically 4 bytes in modern computer hardware.

```
// Create and initialize an integer variable
int myfavNo = 101;

// Get the memory size of this int
printf("%zu", sizeof(myfavNo));
```

Once again think of previous example involving an integer array.
 
```
int myFavNumbers[4] = {11, 21, 43, 77};

// compute and print the size of the myFavNumbers array
printf("%zu", sizeof(myFavNumbers));

```

## Common Pointer Uses
- Accessing arrays and strings efficiently.
- Dynamic memory management.
- Building complex data structures (linked lists, trees).
- Passing arguments to functions by reference (to modify original variables).

## Summary
- Pointers store memory addresses.
- Use `&` to get a variables address.
- Use `*` to read or change the value at the address.
- Pointer arithmetic allows movement through memory locations.
- Learning pointers is essential for understanding advanced data structures like linked lists.

---

This foundational knowledge will prepare students to understand nodes and linked lists effectively in subsequent lessons.
 
