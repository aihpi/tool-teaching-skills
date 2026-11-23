import marimo

app = marimo.App()


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("## Chunking a text\n\nWe split a short text into chunks of three words, which gives three chunks.")
    return


@app.cell(hide_code=True)
def _(mo):
    text = "retrieval augmented generation combines search with a language model"
    words = text.split()
    chunks = [" ".join(words[i:i + 3]) for i in range(0, len(words), 3)]
    mo.md("\n".join(f"- {c}" for c in chunks))
    return (chunks,)


@app.cell(hide_code=True)
def _(chunks, mo):
    assert len(chunks) == 3
    mo.md(f"expected output reached: {len(chunks)} chunks")
    return


if __name__ == "__main__":
    app.run()
