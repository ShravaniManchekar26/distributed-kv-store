import hashlib

class Hashing:
    def __init__(self, nodes):
        self.nodes = nodes

    def get_node(self, key):
        hash_val = int(hashlib.md5(key.encode()).hexdigest(), 16)
        index = hash_val % len(self.nodes)
        return self.nodes[index]

    def get_replica_nodes(self, key):
        index = int(hashlib.md5(key.encode()).hexdigest(), 16) % len(self.nodes)
        return [
            self.nodes[index],
            self.nodes[(index + 1) % len(self.nodes)]
        ]