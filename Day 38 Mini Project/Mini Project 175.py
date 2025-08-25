#Order Processing Queue

def order_processor(orders):
    """Generator that processes orders lazily."""
    total_processed = 0
    i = 0
    while i < len(orders):
        order = orders[i]
        # Check if send() gives a manual override
        override = (yield order)  # yield current order
        if override is not None:
            print(f"🔔 Priority override received: {override}")
            order = override
        print(f"Processing order: {order}")
        total_processed += 1
        i += 1
    return f"All orders processed. Total: {total_processed}"


# --- Example usage ---
orders = ["Order1", "Order2", "Order3", "Order4", "Order5"]

gen = order_processor(orders)

print("Processing orders lazily:")
try:
    print(next(gen))          # start generator
    print(gen.send(None))     # process next
    print(gen.send("VIP Order"))  # send override
    print(next(gen))          # continue normal processing
    print(next(gen))          # continue
    print(next(gen))          # last order
except StopIteration as e:
    print(f"\n✅ Summary: {e.value}")
