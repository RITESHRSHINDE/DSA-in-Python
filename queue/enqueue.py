MAX = 5
Q = [None] * MAX
FRONT = -1
REAR = -1

def enqueue(ITEM):
    global FRONT, REAR

    if REAR == MAX - 1:
        print("Queue Overflow")
    else:
        if FRONT == -1:
            FRONT = 0

        REAR = REAR + 1
        Q[REAR] = ITEM

enqueue(10)
enqueue(20)
enqueue(30)
enqueue(40)
enqueue(60)
# enqueue(70)

print(Q)