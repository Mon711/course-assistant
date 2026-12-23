# AI Engineering Course Assistant

Week 5 learning project: retrieval-augmented generation (RAG).

Current milestone: load local Markdown files, split them by heading and then
by length, and retrieve relevant chunks using the original keyword-scoring
baseline. Each chunk has a source file, section headings and a chunk ID.

## Run

Place your existing Markdown course materials in `data/week5/`. Course
materials and credentials remain local and are excluded from git.

```sh
uv sync
uv run python main.py "vector embeddings"
uv run python main.py "vector embeddings" --chunk-size 1000 --chunk-overlap 200
uv run python -m unittest discover -s tests -v
```

Chunk sizes and overlap are measured in characters. Overlap is a target,
only within a section, not a guarantee of exactly 200 shared characters.
The stable Markdown header splitter normalizes whitespace, so exact formatting
of code examples may require a future extraction improvement. Headers are
retained as metadata; the existing keyword score only searches chunk text.

The experiment currently uses `langchain-text-splitters==1.2.0`.
After changing project dependencies, run `uv sync` to regenerate `uv.lock`
and include the resulting lockfile in the milestone commit.

Semantic retrieval, embeddings, vector storage and answer generation are
future milestones.
