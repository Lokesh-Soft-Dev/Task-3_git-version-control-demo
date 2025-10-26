#!/usr/bin/env python3

def main():
    print("Welcome to DevOps Git Version Control Demo!")
    print("This project demonstrates Git branching strategies.")
    
    # Simple calculator functions
    result = add(5, 3)
    print(f"5 + 3 = {result}")
    
    result = multiply(4, 7)
    print(f"4 * 7 = {result}")

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

if __name__ == "__main__":
    main()