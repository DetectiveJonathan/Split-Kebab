# Split Sort (Kebab Energy Calculator)

A Python-based algorithmic solution for the "Split Sort" problem. This project implements a **Randomized Heap-Ordered Sequence** (Treap) to efficiently manage, split, and merge dynamic sequences of items ("mophies") under strict time constraints.

## 🍢 Problem Setting: The Balgame Club

There are $n$ mophies, each with a unique ID from $1$ to $n$. Initially, they form a single sequence (a "kebab") sorted $1$ to $n$.

The system processes $q$ split operations. For each operation involving mophies $u$ and $v$:
1.  **Validation:** If $u$ and $v$ are in different kebabs, the operation is invalid (Energy = 0).
2.  **Split:** If they are in the same kebab, the segment between $u$ and $v$ (inclusive) is extracted to form a new, independent kebab.
3.  **Rejoin:** The remaining two ends of the original kebab join together to close the gap.
4.  **Energy Calculation:**
    $$\text{Energy} = \text{Size}(\text{New Kebab}) \times \text{Size}(\text{Remaining Kebab})$$

## 📥 Input & Output Format

### Input
* **Line 1:** Two integers $n$ and $q$ ($2 \le n \le 10^6$, $0 \le q \le 10^6$).
* **Next $q$ lines:** Pairs of integers $u_j$ and $v_j$ representing the IDs of the split targets.

### Output
* Output $q$ lines, each containing a single integer representing the energy produced.

## 🧠 Data Structure: Randomized Treap

To solve this problem efficiently, we use a **Treap** (Tree + Heap). A Treap is a binary search tree that maintains two simultaneous properties:

1.  **Sequence Rule (BST Property - Horizontal):**
    * The "key" for the BST is the **implicit index** of the node in the sequence.
    * **Invariant:** For any node, all nodes in its left subtree appear *earlier* in the sequence, and all nodes in its right subtree appear *later*.
    * *Result:* An in-order traversal always yields the correct flat sequence of mophies.

2.  **Heap Rule (Priority Property - Vertical):**
    * Each node is assigned a **random priority** upon creation.
    * **Invariant:** `parent.priority > child.priority` (Max-Heap property).
    * *Result:* Random priorities probabilistically ensure the tree remains balanced with a height of $O(\log N)$, preventing it from degenerating into a linear list.

## ⚙️ Logic of Implementation

The solution relies on three core operations: **Find**, **Split**, and **Merge**.

### 1. `find_position_and_root(node)`
Since mophies are constantly moving between different trees, we cannot rely on static indices. We must dynamically calculate a node's "Rank" (current position) and identify which Kebab (Root) it belongs to.
* **Logic Trace:**
    1.  Start at the given `node`.
    2.  Walk **up** the tree using `parent` pointers until `parent` is `None` (this finds the Root).
    3.  **Accumulate Rank:**
        * If the current node is a **right child**, it means everything in the parent's *left* subtree comes before it.
        * Add `size(parent.left) + 1` to the position counter.
* **Complexity:** $O(\log N)$ (proportional to tree height).

### 2. `merge_sequences(left_seq, right_seq)`
This operation joins two separate kebabs into one, ensuring the `left_seq` comes before the `right_seq`.
* **Logic Trace:**
    1.  **Base Case:** If one tree is empty, return the other.
    2.  **Priority Decision:** Compare the roots' random priorities to satisfy the Heap Rule.
        * **Case A (`left.priority > right.priority`):** `left` stays at the top. We recursively merge `left.right` with `right` to form the new right child.
        * **Case B (`right.priority > left.priority`):** `right` stays at the top. We recursively merge `left` with `right.left` to form the new left child.
    3.  **Update:** Recalculate subtree sizes after the merge.

### 3. `split_sequence(root, position)`
This operation cuts a kebab into two separate trees at a specific index (`position`).
* **Logic Trace:**
    1.  **Determine Cut Location:** Compare `position` with `left_size` (size of the left subtree).
    2.  **Case Left (`position <= left_size`):** The cut is inside the left subtree.
        * Recursively call `split` on the left child.
        * The returned "Right Part" of that split becomes the new left child of the current root.
    3.  **Case Right (`position > left_size`):** The cut is inside the right subtree.
        * Recursively call `split` on the right child (adjusting index by subtracting `left_size + 1`).
        * The returned "Left Part" of that split becomes the new right child of the current root.
    4.  **The "Snip" (`set_parent(root, None)`):** Crucially, when a subtree becomes a new independent root, we explicitly set its parent to `None`. This severs it from its old ancestors, ensuring `find_position_and_root` stops correctly at the new root.

## ⚖️ Justification of Efficiency

Why is the randomized Max-Heap (Treap) necessary?

### 1. The Bottleneck of Naive Approaches
A standard list-based approach (using Python lists or C++ vectors) requires $O(N)$ time for splitting and merging because elements must be shifted in memory.
* **Naive Complexity:** With $Q$ queries and $N$ elements, total time is $O(Q \times N)$.
* **Scale:** For $N, Q = 10^6$, this results in $\approx 10^{12}$ operations, which inevitably leads to a **Time Limit Exceeded (TLE)** error.

### 2. The Treap Advantage ($O(\log N)$)
By using a tree structure, we can move huge chunks of the sequence just by changing a few pointers (the root connections), rather than shifting every element.
* **Problem:** A standard Binary Search Tree (BST) can become unbalanced (e.g., a straight line) if we insert/split in a sorted order, degrading to $O(N)$.
* **Solution (Random Priorities):** By assigning random priorities and enforcing the Heap Rule, the tree structure is mathematically guaranteed to have an expected height of $O(\log N)$.
* **Result:**
    * Find/Split/Merge all run in proportional to height: $O(\log N)$.
    * Total Complexity: $O(N + Q \log N)$.
    * **Scale:** $\approx 10^7$ operations, which fits comfortably within the time limit.

## 🛠 Usage

```bash
# Run the program
python Split_Kebab.py

# Run with input file
python Split_Kebab.py < input.txt
