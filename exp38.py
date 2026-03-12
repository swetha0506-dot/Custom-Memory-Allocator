class MemoryAllocator:

    def __init__(self, size):
        self.memory = [{"start":0, "size":size, "free":True}]
        self.strategy = "first"


    # -----------------------------
    # Change Allocation Strategy
    # -----------------------------
    def set_strategy(self, strategy):
        self.strategy = strategy
        print("Strategy set to:", strategy)


    # -----------------------------
    # malloc
    # -----------------------------
    def malloc(self, size):

        index = -1

        if self.strategy == "first":

            for i, block in enumerate(self.memory):
                if block["free"] and block["size"] >= size:
                    index = i
                    break

        elif self.strategy == "best":

            best_size = float("inf")

            for i, block in enumerate(self.memory):

                if block["free"] and block["size"] >= size and block["size"] < best_size:
                    best_size = block["size"]
                    index = i


        if index == -1:
            print("Memory allocation failed")
            return None


        block = self.memory[index]

        allocated_block = {
            "start": block["start"],
            "size": size,
            "free": False
        }

        remaining = block["size"] - size

        self.memory[index] = allocated_block

        if remaining > 0:
            self.memory.insert(index+1, {
                "start": block["start"] + size,
                "size": remaining,
                "free": True
            })

        print(f"Allocated {size} bytes at address {allocated_block['start']}")
        return allocated_block["start"]


    # -----------------------------
    # free
    # -----------------------------
    def free(self, address):

        for block in self.memory:

            if block["start"] == address and not block["free"]:
                block["free"] = True
                print("Memory freed at address", address)
                self.merge()
                return

        print("Invalid free request")


    # -----------------------------
    # Fragmentation Handling
    # -----------------------------
    def merge(self):

        i = 0

        while i < len(self.memory)-1:

            if self.memory[i]["free"] and self.memory[i+1]["free"]:

                self.memory[i]["size"] += self.memory[i+1]["size"]
                self.memory.pop(i+1)

            else:
                i += 1


    # -----------------------------
    # Display Memory
    # -----------------------------
    def show(self):

        print("\nMemory Layout")

        for block in self.memory:
            status = "Free" if block["free"] else "Allocated"
            print(f"[Address {block['start']} | Size {block['size']} | {status}]")



# -----------------------------
# MAIN PROGRAM
# -----------------------------

allocator = MemoryAllocator(100)


while True:

    print("\n1 malloc")
    print("2 free")
    print("3 show memory")
    print("4 set strategy")
    print("5 exit")

    choice = input("Enter choice: ")


    if choice == "1":

        size = int(input("Enter size: "))
        allocator.malloc(size)


    elif choice == "2":

        addr = int(input("Enter address to free: "))
        allocator.free(addr)


    elif choice == "3":

        allocator.show()


    elif choice == "4":

        strategy = input("Enter strategy (first/best): ")
        allocator.set_strategy(strategy)


    elif choice == "5":
        break