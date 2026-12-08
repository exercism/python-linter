class Record:
    def __init__(self, record_id, parent_id):
        self.record_id = record_id
        self.parent_id = parent_id


class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.children = []


def BuildTree(records):
    if not records:
        return None

    # Sort records by record_id
    records = sorted(records, key=lambda x: x.record_id)

    # Validate record IDs
    for index, record in enumerate(records):
        if record.record_id != index:
            raise ValueError(
                "Record id is invalid or out of order."
            )

    # Validate parent IDs
    for record in records:
        if record.record_id == 0:
            if record.parent_id != 0:
                raise ValueError(
                    "Node parent_id should be smaller than its record_id."
                )

        elif record.parent_id == record.record_id:
            raise ValueError(
                "Only root should have equal record and parent id."
            )

        elif record.parent_id > record.record_id or record.parent_id < 0:
            raise ValueError(
                "Node parent_id should be smaller than its record_id."
            )

    # Create all nodes
    nodes = {
        record.record_id: Node(record.record_id)
        for record in records
    }

    # Build parent-child relationships
    for record in records[1:]:
        parent_node = nodes[record.parent_id]
        child_node = nodes[record.record_id]

        parent_node.children.append(child_node)

    # Return root node
    return nodes[0]