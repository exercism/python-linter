"""Build a tree from records containing node and parent IDs."""


class Record:
    """Store a record ID and its parent ID."""

    def __init__(self, record_id, parent_id):
        self.record_id = record_id
        self.parent_id = parent_id


class Node:
    """Represent a node in the tree."""

    def __init__(self, node_id):
        self.node_id = node_id
        self.children = []


def BuildTree(records):
    """Build and return the root node, or None if records is empty."""
    if not records:
        return None

    records_by_id = {record.record_id: record for record in records}
    expected_ids = set(range(len(records)))

    if (
        len(records_by_id) != len(records)
        or set(records_by_id) != expected_ids
    ):
        raise ValueError("Record id is invalid or out of order.")

    for record in records:
        if record.record_id == 0 and record.parent_id != 0:
            raise ValueError(
                "Node parent_id should be smaller than its record_id."
            )
        if record.record_id != 0 and record.parent_id == record.record_id:
            raise ValueError(
                "Only root should have equal record and parent id."
            )
        if record.parent_id > record.record_id:
            raise ValueError(
                "Node parent_id should be smaller than its record_id."
            )
        if record.parent_id not in records_by_id:
            raise ValueError("Record id is invalid or out of order.")

    nodes = {
        record_id: Node(record_id)
        for record_id in range(len(records))
    }

    for record_id in range(1, len(records)):
        record = records_by_id[record_id]
        nodes[record.parent_id].children.append(nodes[record_id])

    return nodes[0]