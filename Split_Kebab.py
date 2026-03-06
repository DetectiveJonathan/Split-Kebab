import random

# Solution using Randomized Heap-Ordered Sequence Structure
# This is NOT a binary search tree - it's a sequence data structure

class SequenceNode:
    __slots__ = ('id', 'priority', 'left', 'right', 'parent', 'size')

    def __init__(self, mophie_id):
        self.id = mophie_id
        self.priority = random.random()  # Random priority for heap property
        self.left = self.right = self.parent = None
        self.size = 1


def get_size(node):
    return node.size if node else 0


def update_size(node):
    if node:
        node.size = 1 + get_size(node.left) + get_size(node.right)


def set_parent(node, par):
    if node:
        node.parent = par


def merge_sequences(left_seq, right_seq):
    if not left_seq:
        set_parent(right_seq, None)
        return right_seq
    if not right_seq:
        set_parent(left_seq, None)
        return left_seq

    if left_seq.priority > right_seq.priority:
        left_seq.right = merge_sequences(left_seq.right, right_seq)
        set_parent(left_seq.right, left_seq)
        update_size(left_seq)
        return left_seq
    else:
        right_seq.left = merge_sequences(left_seq, right_seq.left)
        set_parent(right_seq.left, right_seq)
        update_size(right_seq)
        return right_seq


def split_sequence(root, position):
    if not root:
        return None, None
    if position <= 0:
        set_parent(root, None)
        return None, root
    if position >= get_size(root):
        set_parent(root, None)
        return root, None

    left_size = get_size(root.left)

    if position <= left_size:
        left_part, root.left = split_sequence(root.left, position)
        set_parent(root.left, root)
        update_size(root)
        set_parent(root, None)
        return left_part, root
    else:
        root.right, right_part = split_sequence(root.right, position - left_size - 1)
        set_parent(root.right, root)
        update_size(root)
        set_parent(root, None)
        return root, right_part


def find_position_and_root(node):
    pos = get_size(node.left) + 1
    curr = node

    while curr.parent:
        if curr.parent.right == curr:
            # We're in right part, add left side + parent
            pos += get_size(curr.parent.left) + 1
        curr = curr.parent

    return pos, curr


def build_treap_cartesian(nodes):
    """
    Builds a valid Treap in O(N) time using a monotonic stack.
    Assumes 'nodes' is a list structured as [None, Node(1), Node(2), ..., Node(n)].
    """
    stack = []
    
    # Iterate through all mophies in their correct sequence order
    for i in range(1, len(nodes)):
        curr = nodes[i]
        last_popped = None
        
        # MONOTONIC STACK LOGIC: Maintain decreasing order of priority.
        # If the current node has a HIGHER priority than the top of the stack,
        # the top of the stack must become a child, not a parent.
        while stack and stack[-1].priority < curr.priority:
            last_popped = stack.pop()
            
        # The nodes we popped have lower priority but came BEFORE 'curr' in sequence.
        # Therefore, the last popped node becomes the left child of 'curr'.
        if last_popped:
            curr.left = last_popped
            set_parent(last_popped, curr)
            
        # The node currently at the top of the stack has HIGHER priority 
        # and came BEFORE 'curr'. Therefore, 'curr' becomes its right child.
        if stack:
            stack[-1].right = curr
            set_parent(curr, stack[-1])
            
        # Push the current node onto the right spine
        stack.append(curr)
        
    # The root of the entire Treap is the node at the very bottom of the stack
    root = stack[0] if stack else None
    
    # Finally, perform a single O(N) post-order traversal to calculate all sizes
        
    update_size(root)
    
    return root


def main():
    n, q = map(int, input().split())

    nodes = [None] + [SequenceNode(i) for i in range(1, n + 1)]

    root = build_balanced_sequence(nodes, 1, n)

    results = []

    for _ in range(q):
        u, v = map(int, input().split())

        node_u = nodes[u]
        node_v = nodes[v]

        pos_u, root_u = find_position_and_root(node_u)
        pos_v, root_v = find_position_and_root(node_v)

        if root_u is not root_v:
            results.append('0')
            continue

        if pos_u > pos_v:
            pos_u, pos_v = pos_v, pos_u

        total_size = get_size(root_u)
        extracted_size = pos_v - pos_u + 1
        remaining_size = total_size - extracted_size
        energy = extracted_size * remaining_size

        results.append(str(energy))

        left_part, rest = split_sequence(root_u, pos_u - 1)

        middle_part, right_part = split_sequence(rest, extracted_size)

        remaining_sequence = merge_sequences(left_part, right_part)

    print('\n'.join(results))


if __name__ == "__main__":
    random.seed(42)
    main()
