import marimo

app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md("## Chunking a text\nWe split a short text into chunks of three words, which gives three chunks.")
    return


@app.cell
def _():
    text = "retrieval augmented generation combines search with a language model"
    words = text.split()
    chunks = [" ".join(words[i:i + 3]) for i in range(0, len(words), 3)]
    print(chunks)
    return (chunks,)


@app.cell
def _(chunks):
    assert len(chunks) == 3
    print("expected output reached:", len(chunks), "chunks")
    return


if __name__ == "__main__":
    app.run()
