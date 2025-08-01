class Node:
    def __init__(self, content, parent=None):
        self.content = content
        self.parent = parent
        self.children = []
        self.summary_of_reasoning = ""
        self.summary_of_result = ""
        self.is_completed = False

    def __str__(self):
        return (f"Content: {self.content}, "
                f"Summary of Reasoning: {self.summary_of_reasoning}, "
                f"Summary of Result: {self.summary_of_result}, "
                f"Is Completed: {self.is_completed}")

class ReasoningTree:
    def __init__(self, root_content):
        self.root = Node(root_content)
        self.active_chain = [self.root]
        self.completed_chains = []

    def insert_thought(self, content):
        """Insert a new thought into the active chain."""
        new_node = Node(content, parent=self.active_chain[-1])
        self.active_chain[-1].children.append(new_node)
        self.active_chain.append(new_node)

    def backtrack_to_node(self, node_in_chain):
        """Backtrack to a specific node in the active chain."""
        if node_in_chain not in self.active_chain:
            raise ValueError("Node is not in the active chain.")
        self.active_chain = self.active_chain[:self.active_chain.index(node_in_chain) + 1]

    def summarize_chain(self, reasoning_summary="", result_summary=""):
        """Summarize the current active chain and mark it as completed."""
        if not self.active_chain:
            raise ValueError("No active chain to summarize.")
        last_node = self.active_chain[-1]
        last_node.summary_of_reasoning = reasoning_summary
        last_node.summary_of_result = result_summary
        last_node.is_completed = True
        self.completed_chains.append(self.active_chain.copy())
        # self.active_chain = []

    # def get_all_completed_chains(self):
    #     """Get all completed chains in the reasoning tree."""
    #     all_chains = []
    #     def dfs(node, chain):
    #         chain.append(node)
    #         if node.is_completed or (not node.children):
    #             all_chains.append(chain.copy())
    #         for child in node.children:
    #             dfs(child, chain)
    #         chain.pop()
    #     dfs(self.root, [])
    #     return all_chains
    def get_all_completed_chains(self):
        """Get all completed chains in the reasoning tree."""
        chains_summary = []
        for chain in self.completed_chains:
            chains_summary.append(chain[-1].summary_of_reasoning)

        return self.completed_chains, chains_summary

    def get_current_active_chain(self):
        """Get the current active chain."""
        return self.active_chain

    def get_partial_tree_view(self, node, depth=2):
        """Get a partial view of the tree around a specific node."""
        node_depth = self._get_node_depth(node)
        partial_tree = []
        start_depth = max(0, node_depth - depth)
        end_depth = node_depth + depth

        def collect(current_node, current_depth):
            if current_depth > end_depth:
                return
            if current_depth >= start_depth:
                partial_tree.append((current_node, current_depth))
            for child in current_node.children:
                collect(child, current_depth + 1)

        collect(self.root, 0)
        return partial_tree
    
    def get_partial_tree_view_without_leaf(self, node, depth=2):
        """Get a partial view of the tree around a specific node, excluding leaf nodes."""
        node_depth = self._get_node_depth(node)
        partial_tree = []
        start_depth = max(0, node_depth - depth)
        end_depth = node_depth + depth

        def collect(current_node, current_depth):
            if current_depth > end_depth:
                return
            if current_depth >= start_depth and current_node.children:
                partial_tree.append((current_node, current_depth))
            for child in current_node.children:
                collect(child, current_depth + 1)

        collect(self.root, 0)
        return partial_tree


    def _get_node_depth(self, node):
        """Get the depth of a node in the tree."""
        depth = 0
        while node.parent:
            node = node.parent
            depth += 1
        return depth

    def print_partial_tree_view(self, node, depth=2):
        """Print a partial view of the tree around a specific node."""
        partial_tree = self.get_partial_tree_view_without_leaf(node, depth)
        result = []
        for n, d in partial_tree:
            result.append("-" * d + n.content)
        return "\n".join(result)

    def print_entire_tree(self, node=None, level=0):
        """Print the entire tree."""
        if node is None:
            node = self.root
        result = []
        prefix = "-" * level
        if node in self.active_chain:
            result.append(f"{prefix}\033[92m{node.content}\033[0m")  # Green text
        else:
            result.append(f"{prefix}{node.content}") 
        for child in node.children:
            result.append(self.print_entire_tree(child, level + 1))
        return "\n".join(result)

    def print_current_active_chain(self):
        """Print the current active chain."""
        return "\n".join(node.content for node in self.active_chain)