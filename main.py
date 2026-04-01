from graph.workflow import graph_app

# Multi-turn conversation dengan Pendekatan A
print("=" * 60)
print("🛍️  Selamat datang di Toko Pakaian Purwadhika! (Pendekatan A)")
print("   Ketik 'quit' / 'exit' / 'q' untuk keluar.")
print("=" * 60)

history = []

while True:
    try:
        user_input = input("\nAnda: ").strip()
    except EOFError:
        # Fallback jika tidak ada interactive terminal (misal: script run)
        print("[Non-interactive mode, keluar otomatis]")
        break

    if not user_input:
        continue

    if user_input.lower() in ["quit", "exit", "q"]:
        print("\nTerima kasih sudah berkunjung! Sampai jumpa! 👋")
        break

    # Invoke graph
    state = {
        "messages": [{"role": "user", "content": user_input}],
        "history": history
    }
    answer = graph_app.invoke(state)["messages"][-1].content

    print(f"\n🤖 Bot: {answer}")

    # Update history untuk konteks percakapan berikutnya
    history.append(f"User: {user_input}")
    history.append(f"Bot: {answer}")