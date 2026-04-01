from model.model_ai import llm
from typing import Literal
from graph.graph import State
from langgraph.prebuilt import create_react_agent
from data.data_all import PRODUCTS, PROMOS
from tools.date import datetime_info 

def filter_agent(state: State):
    """
    Node ini mengklasifikasikan intent pertanyaan user.
    Output: string 'product', 'promo', atau 'other'
    """
    question = state["messages"][0]  # pertanyaan asli user
    history  = state["history"]

    prompt = f"""Kamu adalah agent klasifikasi. Tugasmu adalah mengklasifikasikan pertanyaan pelanggan
menjadi TEPAT SATU dari tiga kategori berikut: [product, promo, other].

Aturan:
- Jawab HANYA dengan kata: product, promo, atau other
- Tanpa tanda baca, spasi tambahan, atau penjelasan apapun

Contoh:
- 'Berapa harga jaket?' -> product
- 'Ada diskon hari ini?' -> promo
- 'Toko buka jam berapa?' -> other

chat history: {history}
question: {question}"""

    response = llm.invoke(prompt)
    return {"messages": [response]}

print("✅ filter_agent node siap")

def product_agent(state: State):
    """
    Node ini menjawab pertanyaan seputar produk toko.
    PENTING: Ambil messages[0], yaitu pertanyaan ASLI user,
    bukan messages[-1] yang berisi output 'product' dari filter_agent.
    """
    question = state["messages"][0]  # ← pertanyaan asli, BUKAN hasil filter
    history  = state["history"]

    prompt = f"""Kamu adalah chatbot yang membantu pelanggan dalam percakapan tentang produk fashion
dari "Toko Pakaian Purwadhika". Jawab pertanyaan dengan ramah, sopan, dan persuasif dalam menawarkan
barang kepada pelanggan. Gunakan chat history untuk menangkap konteks percakapan.

{PRODUCTS}

chat history: {history}
question: {question}"""

    response = llm.invoke(prompt)
    return {"messages": [response]}

print("✅ product_agent node siap")

def promo_agent(state: State):
    """
    Node ini menjawab pertanyaan seputar promo toko.
    """
    question = state["messages"][0]
    history  = state["history"]

    prompt = f"""Kamu adalah chatbot yang membantu pelanggan dalam percakapan tentang promo
yang ditawarkan oleh "Toko Pakaian Purwadhika". Jawab dengan ramah dan sopan.
Gunakan chat history untuk menangkap konteks percakapan.

{PROMOS}

chat history: {history}
question: {question}"""
    tools = [datetime_info]
    agent = create_react_agent(llm, tools)
    response = agent.invoke(prompt)
    return {"messages": [response]}

print("✅ promo_agent node siap")

def basic_agent(state: State):
    """
    Node ini menjawab pertanyaan umum yang tidak masuk kategori
    produk atau promo.
    """
    question = state["messages"][0]
    history  = state["history"]

    prompt = f"""Kamu adalah chatbot "Toko Pakaian Purwadhika" yang akan membantu menjawab
pertanyaan pelanggan. Jawab pertanyaan dengan ramah dan sopan.
Gunakan chat history untuk menangkap konteks percakapan.

chat history: {history}
question: {question}"""

    response = llm.invoke(prompt)
    return {"messages": [response]}

print("✅ basic_agent node siap")
print("\n📋 Summary nodes yang tersedia:")
print("   1. filter_agent  → mengklasifikasi intent")
print("   2. product_agent → menjawab tentang produk")
print("   3. promo_agent   → menjawab tentang promo")
print("   4. basic_agent   → menjawab pertanyaan umum")


def classify_flow(state: State) -> Literal["product_agent", "promo_agent", "basic_agent"]:
    """
    Fungsi routing: membaca output filter_agent dan menentukan node berikutnya.
    Return type harus berupa string nama node yang valid.
    """
    # Ambil output TERAKHIR dari filter_agent
    classification = state["messages"][-1].content.strip().lower()

    print(f"   🔀 Routing ke: '{classification}'")

    if classification == "product":
        return "product_agent"
    elif classification == "promo":
        return "promo_agent"
    else:
        return "basic_agent"

print("✅ classify_flow routing function siap")