# Simulating a Print Queue

This repository contains a solution for simulating the behavior of a printer system using a queue data structure. The system processes print jobs following the First-In-First-Out (FIFO) principle.

## Problem Statement
In an office, there is a shared printer, and multiple employees send print jobs to the printer. These print jobs are processed in the order they are received.

The system needs to:
1. Accept print jobs (which consist of a name and a number of pages).
2. Process jobs one by one in the order they were received.

## Solution Implementations

The implementation consists of two main classes in `printer_queue.py`:

### 1. `Queue` Class
A custom class that implements a basic FIFO Queue using a Python list. It supports the following operations:
- `enqueue(item)`: Adds an item to the end of the queue.
- `dequeue()`: Removes and returns the item from the front of the queue.
- `peek()`: Returns the item at the front of the queue without removing it.
- `isEmpty()`: Returns a boolean indicating whether the queue is empty.

### 2. `PrinterQueue` Class
A class that manages the print jobs using the `Queue` data structure:
- `add_job(name, pages)`: Creates a job dictionary and enqueues it.
- `process_jobs()`: Loops through the queue, dequeuing and "processing" each job until the queue is empty.
- `print_queue()`: Displays all currently pending jobs in the queue.

## How to Run

1. Make sure you have Python installed on your machine.
2. Run the script from your terminal:
   ```bash
   python printer_queue.py
   ```
3. You will see output demonstrating jobs being added to the queue, viewing the current queue status, and processing the jobs sequentially.
