class Queue:
    """A simple FIFO (First-In-First-Out) queue implementation."""
    def __init__(self):
        # Initialize an empty list to store queue items
        self.items = []

    def enqueue(self, item):
        """Add an item to the end of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the item from the front of the queue."""
        if not self.isEmpty():
            # pop(0) removes the first element from the list
            return self.items.pop(0)
        return None

    def peek(self):
        """Return the item at the front of the queue without removing it."""
        if not self.isEmpty():
            return self.items[0]
        return None

    def isEmpty(self):
        """Check if the queue is empty."""
        return len(self.items) == 0

class PrinterQueue:
    """Simulates a printer queue using the Queue class."""
    def __init__(self):
        # Initialize the printer queue with our Queue data structure
        self.queue = Queue()

    def add_job(self, name, pages):
        """Add a print job to the queue."""
        # Create a dictionary to represent the print job
        job = {'name': name, 'pages': pages}
        self.queue.enqueue(job)
        print(f"Job added: '{name}' ({pages} pages)")

    def process_jobs(self):
        """Process all jobs in the queue one by one."""
        print("Processing print jobs...")
        if self.queue.isEmpty():
            print("No jobs to process.")
            return

        # Continue processing until the queue is empty
        while not self.queue.isEmpty():
            # Dequeue the job at the front of the queue
            job = self.queue.dequeue()
            print(f"Processing job: '{job['name']}' ({job['pages']} pages)")
            
        print("All jobs processed successfully.")

    def print_queue(self):
        """Display the current jobs waiting in the queue."""
        if self.queue.isEmpty():
            print("The print queue is empty.")
        else:
            print("Current print queue:")
            # Iterate through the underlying list to display jobs
            for index, job in enumerate(self.queue.items, start=1):
                print(f"{index}. '{job['name']}' ({job['pages']} pages)")

# Test the Solution
if __name__ == "__main__":
    printer = PrinterQueue()
    
    print("--- Adding Jobs ---")
    # Adding multiple print jobs
    printer.add_job("Quarterly Report", 15)
    printer.add_job("Meeting Agenda", 2)
    printer.add_job("Marketing Presentation", 25)
    
    print("\n--- Viewing Queue ---")
    # Printing the queue
    printer.print_queue()
    
    print("\n--- Processing Jobs ---")
    # Processing the jobs
    printer.process_jobs()
    
    print("\n--- Viewing Queue Again ---")
    # Verifying queue is empty
    printer.print_queue()
