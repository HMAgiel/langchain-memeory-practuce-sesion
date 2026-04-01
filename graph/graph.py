from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class State(TypedDict):
    # add_messages = operator append (bukan replace)
    # Sehingga setiap node yang return messages akan ditambahkan, bukan menimpa
    messages: Annotated[list, add_messages]
    history: list

print("✅ State berhasil didefinisikan")
print("   Fields:", list(State.__annotations__.keys()))