"""
SORTING VISUALIZER PROJECT
--------------------------
This project visualizes how different sorting algorithms work step by step.

Algorithms implemented:
1. Bubble Sort
2. Quick Sort
3. Merge Sort

Instead of just outputting the final sorted array, we show each step
of the sorting process using an animated bar chart.

Key Learning Goals:
- Understand how sorting algorithms actually move data around
- Compare algorithm efficiency (Bubble vs Quick vs Merge)
- Practice Python concepts (generators, recursion, visualization)
"""

# Import libraries
import matplotlib.pyplot as plt
import random
import time


# ==================================================
# 1. BUBBLE SORT
# ==================================================
def bubble_sort(arr):
    """
    Bubble Sort Algorithm:
    - Repeatedly compares adjacent elements
    - Swaps them if they are in the wrong order
    - Largest element bubbles up to the end after each pass

    Time Complexity: O(n^2) (slow)
    Space Complexity: O(1) (in-place)

    Generator: yields the array after every swap so we can see the process
    """
    n = len(arr)
    for i in range(n):
        # After i passes, last i elements are already sorted
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap if out of order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
            yield arr.copy()  # Show current state of the array


# ==================================================
# 2. QUICK SORT
# ==================================================
def quick_sort(arr, low, high):
    """
    Quick Sort Algorithm:
    - Choose a pivot
    - Partition array into smaller (< pivot) and larger (> pivot)
    - Recursively sort left and right parts

    Average Time: O(n log n)
    Worst Time: O(n^2) (if pivot choice is poor)
    Space: O(log n) for recursion

    Generator: yields array state after each partitioning swap
    """
    if low < high:
        pivot_index, states = partition(arr, low, high)

        # Yield all states from partitioning step
        for state in states:
            yield state

        # Recursively quicksort left and right subarrays
        yield from quick_sort(arr, low, pivot_index - 1)
        yield from quick_sort(arr, pivot_index + 1, high)
    else:
        yield arr.copy()


def partition(arr, low, high):
    """
    Partition step of Quick Sort:
    - Last element = pivot
    - All smaller elements moved to left
    - All larger elements moved to right
    """
    pivot = arr[high]
    i = low  # index of smaller element
    states = []  # store states of array for visualization

    for j in range(low, high):
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]  # swap smaller element forward
            i += 1
        states.append(arr.copy())  # record array state

    # Place pivot in correct position
    arr[i], arr[high] = arr[high], arr[i]
    states.append(arr.copy())
    return i, states


# ==================================================
# 3. MERGE SORT
# ==================================================
def merge_sort(arr, left, right):
    """
    Merge Sort Algorithm:
    - Split array into halves
    - Recursively sort each half
    - Merge the two sorted halves back together

    Time Complexity: O(n log n)
    Space Complexity: O(n) (needs extra space for merging)

    Generator: yields array state during merging
    """
    if left >= right:
        yield arr.copy()
        return

    mid = (left + right) // 2

    # Recursively sort left and right halves
    yield from merge_sort(arr, left, mid)
    yield from merge_sort(arr, mid + 1, right)

    # Merge sorted halves
    yield from merge(arr, left, mid, right)


def merge(arr, left, mid, right):
    """
    Merge two sorted halves into a single sorted array.
    """
    merged = []
    left_arr = arr[left:mid + 1].copy()
    right_arr = arr[mid + 1:right + 1].copy()

    i = j = 0

    # Compare elements from both halves and merge in order
    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            merged.append(left_arr[i])
            i += 1
        else:
            merged.append(right_arr[j])
            j += 1

        # Update array state for visualization
        arr[left:right + 1] = merged + left_arr[i:] + right_arr[j:]
        yield arr.copy()

    # Add any remaining elements
    arr[left:right + 1] = merged + left_arr[i:] + right_arr[j:]
    yield arr.copy()


# ==================================================
# SIMPLE VISUALIZATION FUNCTION (NO ANIMATION)
# ==================================================
def visualize_step_by_step(sort_name, generator, arr):
    """
    Creates a step-by-step visualization of the sorting process.
    Shows each step and waits for user input to continue.
    """
    print(f"\n{sort_name} Visualization:")
    print("=" * 50)

    # Create initial plot
    plt.ion()  # Turn on interactive mode
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_title(sort_name, fontsize=16)
    ax.set_ylim(0, max(arr) * 1.1)

    bars = ax.bar(range(len(arr)), arr, align='edge', color='lightblue')
    text = ax.text(0.02, 0.95, "Step: 0", transform=ax.transAxes, fontsize=12)

    plt.draw()
    plt.pause(0.1)

    step = 0
    input("Press Enter to start visualization...")

    # Process each step
    for state in generator:
        step += 1

        # Update the bars
        for i, bar in enumerate(bars):
            bar.set_height(state[i])

        # Update the step counter
        text.set_text(f"Step: {step}")

        plt.draw()
        plt.pause(0.01)  # Short pause to update the display

        # Pause every 10 steps or for important changes
        if step % 10 == 0:
            input(f"Step {step}. Press Enter to continue...")

    # Final state
    for i, bar in enumerate(bars):
        bar.set_height(state[i])
        bar.set_color('green')  # Mark as sorted

    text.set_text(f"Complete! Total steps: {step}")
    plt.draw()

    print(f"\n{sort_name} completed in {step} steps!")
    print(f"Final sorted array: {state}")

    input("Press Enter to close this visualization and continue...")
    plt.close(fig)
    plt.ioff()  # Turn off interactive mode


# ==================================================
# TEXT-BASED VISUALIZATION (FALLBACK)
# ==================================================
def visualize_text(sort_name, generator, arr):
    """
    Text-based visualization for environments where matplotlib doesn't work.
    """
    print(f"\n{sort_name} Text Visualization:")
    print("=" * 50)
    print(f"Initial array: {arr}")

    step = 0
    for state in generator:
        step += 1
        if step % 50 == 0:  # Show progress every 50 steps
            print(f"Step {step}: {state}")

    print(f"\n{sort_name} completed in {step} steps!")
    print(f"Final sorted array: {state}")


# ==================================================
# MAIN PROGRAM
# ==================================================
if __name__ == "__main__":
    # Create a random array of integers
    N = 15  # Smaller array for easier visualization
    arr = [random.randint(1, 100) for _ in range(N)]

    print("Sorting Visualizer")
    print("=================")
    print(f"Array to sort: {arr}")
    print()

    # Ask user which visualization method to use
    print("Choose visualization method:")
    print("1. Graphical (requires matplotlib)")
    print("2. Text-based (works everywhere)")

    viz_choice = input("Enter your choice (1-2): ").strip()

    # Ask user which algorithm to visualize
    print("\nChoose sorting algorithm to visualize:")
    print("1. Bubble Sort")
    print("2. Quick Sort")
    print("3. Merge Sort")
    print("4. All algorithms")

    algo_choice = input("Enter your choice (1-4): ").strip()

    algorithms = {
        "1": ("Bubble Sort", bubble_sort),
        "2": ("Quick Sort", lambda arr: quick_sort(arr, 0, len(arr)-1)),
        "3": ("Merge Sort", lambda arr: merge_sort(arr, 0, len(arr)-1))
    }

    if viz_choice == "1":
        visualize_func = visualize_step_by_step
    else:
        visualize_func = visualize_text

    if algo_choice == "4":
        # Show all algorithms
        for algo_name, algo_func in algorithms.values():
            visualize_func(algo_name, algo_func(arr.copy()), arr.copy())
            time.sleep(1)
    elif algo_choice in algorithms:
        algo_name, algo_func = algorithms[algo_choice]
        visualize_func(algo_name, algo_func(arr.copy()), arr.copy())
    else:
        print("Invalid choice. Showing Bubble Sort as default.")
        visualize_func("Bubble Sort", bubble_sort(arr.copy()), arr.copy())

    print("\nVisualization completed!")