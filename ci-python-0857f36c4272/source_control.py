import idna
from abstraction_sdist_59074d0648dc import sdistDependency_59074d0648dc
def sdistConsumer_59074d0648dc():
    return sdistDependency_59074d0648dc() if idna.encode("example.com") else "control-failed"
