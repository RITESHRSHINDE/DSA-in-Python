import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# --- 1. SELECTION SORT GENERATOR ---
def selection_sort_steps(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            # Yield current scanning index (j) and current minimum (min_idx)
            yield arr, (j, min_idx), i
            if arr[j] < arr[min_idx]:
                min_idx = j
                yield arr, (j, min_idx), i
        
        # Swap the found minimum element with the first unsorted element
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        yield arr, (i, min_idx), i + 1
    yield arr, (), n  # Final sorted state

# --- 2. MERGE SORT GENERATOR ---
def merge_sort_steps(arr, start=0, end=None):
    if end is None:
        end = len(arr)
    if end - start > 1:
        mid = (start + end) // 2
        yield from merge_sort_steps(arr, start, mid)
        yield from merge_sort_steps(arr, mid, end)

        # Merge the two sorted halves in-place for visualization
        left = arr[start:mid]
        right = arr[mid:end]
        i = j = 0
        k = start

        while i < len(left) and j < len(right):
            yield arr, (k, mid + j), -1
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            yield arr, (k,), -1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            yield arr, (k,), -1
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            yield arr, (k,), -1
            j += 1
            k += 1

    if start == 0 and end == len(arr):
        yield arr, (), len(arr)  # Final sorted state

# --- 3. SETUP & ANIMATION ---
n_elements = 30
data = [random.randint(5, 100) for _ in range(n_elements)]

# Choose algorithm: "selection" or "merge"
ALGO = "selection"  

if ALGO == "selection":
    generator = selection_sort_steps(data)
    title = "Selection Sort Visualization"
else:
    generator = merge_sort_steps(data)
    title = "Merge Sort Visualization"

fig, ax = plt.subplots()
ax.set_title(title)
bars = ax.bar(range(len(data)), data, align="edge", color="skyblue")
ax.set_xlim(0, n_elements)
ax.set_ylim(0, 110)

def update_fig(frame_data, bars):
    arr, active_indices, sorted_cutoff = frame_data
    for idx, (bar, val) in enumerate(zip(bars, arr)):
        bar.set_height(val)
        if idx in active_indices:
            bar.set_color("crimson")        # Currently being compared/written
        elif idx < sorted_cutoff:
            bar.set_color("mediumseagreen") # Locked in final sorted position
        else:
            bar.set_color("skyblue")        # Unsorted
    return bars

ani = animation.FuncAnimation(
    fig,
    func=update_fig,
    fargs=(bars,),
    frames=generator,
    interval=40,
    repeat=False,
    cache_frame_data=False
)

plt.show()
