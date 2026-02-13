#!/usr/bin/env python3
"""
Simple Python script created via GitHub MCP Server
This script demonstrates basic Python functionality
"""

def main():
    """Main function that runs the program"""
    print("Hello from GitHub MCP Server!")
    print("This repository was created and populated automatically.")
    
    # Demonstrate some Python features
    numbers = [1, 2, 3, 4, 5]
    print(f"\nList of numbers: {numbers}")
    
    # Calculate sum
    total = sum(numbers)
    print(f"Sum of numbers: {total}")
    
    # Calculate average
    average = total / len(numbers)
    print(f"Average of numbers: {average:.2f}")
    
    # Demonstrate a simple function
    def square(x):
        return x * x
    
    print(f"\nSquares of numbers:")
    for num in numbers:
        print(f"  {num}² = {square(num)}")
    
    print("\nScript executed successfully!")

if __name__ == "__main__":
    main()