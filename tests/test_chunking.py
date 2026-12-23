import unittest

from chunking import chunk_documents
from retrieval import keyword_search


class ChunkingTests(unittest.TestCase):
    def test_sections_preserve_source_and_headings(self):
        documents = [{
            "source": "lesson.md",
            "text": "# RAG\n## Embeddings\nVector representations.\n"
                    "## Retrieval\nFind relevant passages.",
        }]
        chunks = chunk_documents(documents)
        self.assertEqual(len(chunks), 2)
        self.assertEqual(chunks[0]["source"], "lesson.md")
        self.assertEqual(chunks[0]["headings"], {"h1": "RAG", "h2": "Embeddings"})
        self.assertEqual(chunks[1]["headings"], {"h1": "RAG", "h2": "Retrieval"})
        self.assertNotEqual(chunks[0]["chunk_id"], chunks[1]["chunk_id"])

    def test_long_section_has_bounded_chunks_and_overlap(self):
        text = "abcdefghijklmnopqrstuvwxyz" * 90
        chunks = chunk_documents([{"source": "long.md", "text": text}])
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(0 < len(chunk["text"]) <= 1000 for chunk in chunks))
        self.assertEqual(chunks[0]["text"][-200:], chunks[1]["text"][:200])

    def test_keyword_search_works_with_chunks(self):
        documents = [{
            "source": "lesson.md",
            "text": "# Topic\n## Vectors\nVector embeddings are useful.\n"
                    "## Other\nThe sky is blue.",
        }]
        results = keyword_search("vector embeddings", chunk_documents(documents))
        self.assertEqual(results[0]["score"], 2)
        self.assertEqual(results[0]["headings"]["h2"], "Vectors")

    def test_no_documents(self):
        self.assertEqual(chunk_documents([]), [])


if __name__ == "__main__":
    unittest.main()
