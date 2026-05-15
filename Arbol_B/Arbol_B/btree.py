
class BTreeNode:
    def __init__(self, leaf=True):
        self.leaf = leaf
        self.keys = []
        self.children = []


class BTree:
    def __init__(self, degree):
        if degree < 2:
            raise ValueError("El grado minimo del Arbol B debe ser 2")
        self.degree = degree
        self.root = BTreeNode(True)

    def search(self, key, node=None):
        if node is None:
            node = self.root

        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        if i < len(node.keys) and key == node.keys[i]:
            return True

        if node.leaf:
            return False

        return self.search(key, node.children[i])

    def insert(self, key):
        root = self.root
        if len(root.keys) == (2 * self.degree) - 1:
            new_root = BTreeNode(False)
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self.root = new_root
            self._insert_non_full(new_root, key)
        else:
            self._insert_non_full(root, key)

    def _insert_non_full(self, node, key):
        i = len(node.keys) - 1

        if node.leaf:
            node.keys.append(None)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            if len(node.children[i].keys) == (2 * self.degree) - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            self._insert_non_full(node.children[i], key)

    def _split_child(self, parent, index):
        degree = self.degree
        full_child = parent.children[index]
        new_child = BTreeNode(full_child.leaf)

        parent.keys.insert(index, full_child.keys[degree - 1])
        parent.children.insert(index + 1, new_child)

        new_child.keys = full_child.keys[degree:]
        full_child.keys = full_child.keys[:degree - 1]

        if not full_child.leaf:
            new_child.children = full_child.children[degree:]
            full_child.children = full_child.children[:degree]

    def delete(self, key):
        self._delete(self.root, key)
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]

    def _delete(self, node, key):
        degree = self.degree
        idx = self._find_key(node, key)

        if idx < len(node.keys) and node.keys[idx] == key:
            if node.leaf:
                node.keys.pop(idx)
            else:
                self._delete_internal_node(node, key, idx)
        else:
            if node.leaf:
                return

            flag = idx == len(node.keys)
            if len(node.children[idx].keys) < degree:
                self._fill(node, idx)

            if flag and idx > len(node.keys):
                self._delete(node.children[idx - 1], key)
            else:
                self._delete(node.children[idx], key)

    def _find_key(self, node, key):
        idx = 0
        while idx < len(node.keys) and node.keys[idx] < key:
            idx += 1
        return idx

    def _delete_internal_node(self, node, key, idx):
        degree = self.degree

        if len(node.children[idx].keys) >= degree:
            predecessor = self._get_predecessor(node, idx)
            node.keys[idx] = predecessor
            self._delete(node.children[idx], predecessor)
        elif len(node.children[idx + 1].keys) >= degree:
            successor = self._get_successor(node, idx)
            node.keys[idx] = successor
            self._delete(node.children[idx + 1], successor)
        else:
            self._merge(node, idx)
            self._delete(node.children[idx], key)

    def _get_predecessor(self, node, idx):
        current = node.children[idx]
        while not current.leaf:
            current = current.children[-1]
        return current.keys[-1]

    def _get_successor(self, node, idx):
        current = node.children[idx + 1]
        while not current.leaf:
            current = current.children[0]
        return current.keys[0]

    def _fill(self, node, idx):
        if idx != 0 and len(node.children[idx - 1].keys) >= self.degree:
            self._borrow_from_previous(node, idx)
        elif idx != len(node.children) - 1 and len(node.children[idx + 1].keys) >= self.degree:
            self._borrow_from_next(node, idx)
        else:
            if idx != len(node.children) - 1:
                self._merge(node, idx)
            else:
                self._merge(node, idx - 1)

    def _borrow_from_previous(self, node, idx):
        child = node.children[idx]
        sibling = node.children[idx - 1]

        child.keys.insert(0, node.keys[idx - 1])
        if not child.leaf:
            child.children.insert(0, sibling.children.pop())

        node.keys[idx - 1] = sibling.keys.pop()

    def _borrow_from_next(self, node, idx):
        child = node.children[idx]
        sibling = node.children[idx + 1]

        child.keys.append(node.keys[idx])
        if not child.leaf:
            child.children.append(sibling.children.pop(0))

        node.keys[idx] = sibling.keys.pop(0)

    def _merge(self, node, idx):
        child = node.children[idx]
        sibling = node.children[idx + 1]

        child.keys.append(node.keys.pop(idx))
        child.keys.extend(sibling.keys)

        if not child.leaf:
            child.children.extend(sibling.children)

        node.children.pop(idx + 1)

    def traverse(self, node=None):
        if node is None:
            node = self.root

        result = []
        for i, key in enumerate(node.keys):
            if not node.leaf:
                result.extend(self.traverse(node.children[i]))
            result.append(key)

        if not node.leaf:
            result.extend(self.traverse(node.children[-1]))

        return result

    def export_graphviz(self, filename="arbol_b"):
        try:
            from graphviz import Digraph
        except ImportError:
            print("Debe instalar Graphviz con: pip install graphviz")
            return

        dot = Digraph(comment="Arbol B")
        self._add_nodes(dot, self.root)
        dot.render(filename, format="png", cleanup=True)
        print(f"Grafica generada: {filename}.png")

    def _add_nodes(self, dot, node, counter=[0]):
        node_id = str(counter[0])
        counter[0] += 1
        label = " | ".join(str(k) for k in node.keys)
        dot.node(node_id, label=label, shape="record")

        for child in node.children:
            child_id = self._add_nodes(dot, child, counter)
            dot.edge(node_id, child_id)

        return node_id
