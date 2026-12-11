import ollama

res = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": "Explain a CrashLoopBackOff in 2 lines"}],
)

print(res["message"]["content"])