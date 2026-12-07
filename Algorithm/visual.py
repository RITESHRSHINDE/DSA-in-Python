import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 1. Sorting algorithm as a generator
def bubble_sort_steps(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Yield current array state and the indices being compared
            yield arr, (j, j + 1)
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                yield arr, (j, j + 1)
        if not swapped:
            break
    yield arr, ()  # Final sorted state

# 2. Setup data and figure
n_elements = 25
data = [random.randint(5, 100) for _ in range(n_elements)]

fig, ax = plt.subplots()
ax.set_title("Bubble Sort Visualization")
bars = ax.bar(range(len(data)), data, align="edge", color="skyblue")
ax.set_xlim(0, n_elements)
ax.set_ylim(0, 110)

# 3. Frame update function
def update_fig(frame_data, bars):
    arr, active_indices = frame_data
    for idx, (bar, val) in enumerate(zip(bars, arr)):
        bar.set_height(val)
        # Highlight elements currently being compared/swapped in red
        if idx in active_indices:
            bar.set_color("crimson")
        else:
            bar.set_color("skyblue")
    return bars

# 4. Run animation
ani = animation.FuncAnimation(
    fig,
    func=update_fig,
    fargs=(bars,),
    frames=bubble_sort_steps(data),
    interval=50,  # Delay between frames in milliseconds
    repeat=False,
    cache_frame_data=False
)

plt.show()
