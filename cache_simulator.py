# Direct-Mapped Cache Simulator

# Cache with 4 blocks, each initially empty
cache = [{'tag': None, 'valid': False} for _ in range(4)]

def hex_to_bin(hex_addr):
    return bin(int(hex_addr, 16))[2:].zfill(16)  # Assuming 16-bit addresses

while True:
    address = input("Enter memory address in hex (or 'q' to quit): ").strip()

    if address.lower() == 'q':
        print("Exiting Program.")
        break

    try:
        binary_addr = hex_to_bin(address)
    except:
        print("Invalid hex input. Try again.")
        continue

    # Address breakdown
    offset_bits = 8   # 256 bytes/block
    index_bits = 2    # 4 cache blocks
    tag_bits = 16 - (offset_bits + index_bits)

    tag = binary_addr[:tag_bits]
    index = int(binary_addr[tag_bits:tag_bits + index_bits], 2)
    offset = binary_addr[-offset_bits:]

    print(f"\n Address: {address} (hex) → {binary_addr} (bin)")
    print(f"    Tag bits:    {tag}")
    print(f"    Index bits:  {binary_addr[tag_bits:tag_bits + index_bits]} (Block {index})")
    print(f"    Offset bits: {offset}")

    block = cache[index]

    if block['valid'] and block['tag'] == tag:
        print("HIT: Block already contains the tag.")
    else:
        print("MISS: Block does not contain the tag.")

        # Calculate memory block brought into cache
        mem_block_num = (int(address, 16) // 256) * 256
        new_tag = tag
        print(f"    Bringing memory block starting at {hex(mem_block_num).upper()} into cache block {index}.")
        print(f"    Updating cache block {index} with new tag: {new_tag}")

        # Update cache
        cache[index]['tag'] = new_tag
        cache[index]['valid'] = True

    print(f"   Cache status:")
    for i, b in enumerate(cache):
        print(f"      Block {i}: Tag={b['tag']}, Valid={'Yes' if b['valid'] else 'No'}")
    print("-" * 50)
