/**
 * Program to calculate the sum of all numbers from 0 to n using a for loop
 */

// Import readline module for user input in Node.js
import * as readline from 'readline';

// Create readline interface
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

// Function to calculate sum from 0 to n
function calculateSum(n: number): number {
  let sum = 0;

  // Use for loop to add all numbers from 0 to n
  for (let i = 0; i <= n; i++) {
    sum += i;
  }

  return sum;
}

// Get input from user
rl.question('Enter an integer n: ', (input: string) => {
  const n = parseInt(input);

  // Validate input
  if (isNaN(n)) {
    console.log('Error: Please enter a valid integer');
  } else if (n < 0) {
    console.log('Error: Please enter a non-negative integer');
  } else {
    const result = calculateSum(n);
    console.log(`The sum of all numbers from 0 to ${n} is: ${result}`);
  }

  rl.close();
});
