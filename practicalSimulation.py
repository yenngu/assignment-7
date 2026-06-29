# bytes per page
PAGE_SIZE = 256
# total logical pages
NUM_PAGES = 16
# total physical frames
NUM_FRAMES = 8

# maps pages to frames
page_table = {}

# initialize empty page table
for i in range(NUM_PAGES):
    page_table[i] = {"frame": -1, "valid": False}

# load page into memory
def load_page(page_num, frame_num):
    # assign physical frame
    page_table[page_num]["frame"] = frame_num
    # mark as valid
    page_table[page_num]["valid"] = True
    print(f"Page {page_num} successfully loaded into Frame {frame_num}.")

# convert to physical address
def translate(logical_address):
    print(f"Translating Logical Address: {logical_address}")
    
    # find page number
    page_num = logical_address // PAGE_SIZE
    # find page offset
    offset = logical_address % PAGE_SIZE
    
    # check out of bounds
    if page_num not in page_table:
        print("address is too large.\n")
        return

    # look up page
    entry = page_table[page_num]
    
    # check if in memory
    if entry["valid"] == True:
        frame_num = entry["frame"]
        # calculate physical address
        physical_address = (frame_num * PAGE_SIZE) + offset
        print(f" hit: page {page_num} in frame {frame_num}")
        print(f" physical address is: {physical_address}\n")
    else:
        # Page fault occurs
        print(f" page {page_num} not in memory.")
        print(" page fault\n")

print("loading Memory")
# load test pages
load_page(4, 1)
load_page(7, 4)
print("\ntranslation tests")

# test valid address
address1 = int(input("enter a valid logical address : "))
translate(address1)

# test valid address
address2 = int(input("enter another valid logical address : "))
translate(address2)

# test invalid address
address3 = int(input("enter an invalid logical address to test page fault: "))
translate(address3)