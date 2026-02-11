import logging


parent = logging.getLogger("parent")
parent_stream_handler = logging.StreamHandler()
parent_stream_handler.setFormatter(logging.Formatter("Parent = %(message)s"))
parent.addHandler(parent_stream_handler)

# To connect with parent and child using <parent>.<child>
child = logging.getLogger("parent.child")
child_stream_handler = logging.StreamHandler()
child_stream_handler.setFormatter(logging.Formatter("Child = %(message)s"))
child.addHandler(child_stream_handler)

# To stop propagtion(meaning towards parent)
child.propagate = False
child.warning("This is a warning message")
