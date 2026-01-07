import re
from transformers import pipeline

class ArticleSummarizer:
    def __init__(self):
        self.summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn"
        )
        self.max_chunk_words = 900  # safe limit for BART

    # ----------- PUBLIC METHOD -----------
    def summarize(self, text: str):
        text = self._clean_input(text)

        word_count = len(text.split())

        if word_count < 80:
            return text  # too short to summarize meaningfully

        if word_count <= self.max_chunk_words:
            return self._summarize_single(text)

        return self._summarize_long(text)

    # ----------- INTERNAL METHODS -----------

    def _summarize_single(self, text: str):
        min_len, max_len = self._dynamic_lengths(text)

        summary = self.summarizer(
            text,
            min_length=min_len,
            max_length=max_len,
            do_sample=False
        )[0]["summary_text"]

        return self._clean_output(summary)

    def _summarize_long(self, text: str):
        chunks = self._chunk_text(text)
        summaries = []

        for chunk in chunks:
            min_len, max_len = self._dynamic_lengths(chunk)
            result = self.summarizer(
                chunk,
                min_length=min_len,
                max_length=max_len,
                do_sample=False
            )[0]["summary_text"]
            summaries.append(result)

        combined = " ".join(summaries)
        return self._clean_output(combined)

    # ----------- UTILITIES -----------

    def _dynamic_lengths(self, text: str):
        words = len(text.split())
        max_len = min(150, int(words * 0.4))
        min_len = max(40, int(words * 0.2))
        return min_len, max_len

    def _chunk_text(self, text: str):
        words = text.split()
        chunks = []
        for i in range(0, len(words), self.max_chunk_words):
            chunk = " ".join(words[i:i + self.max_chunk_words])
            chunks.append(chunk)
        return chunks

    def _clean_input(self, text: str):
        return re.sub(r"\s+", " ", text).strip()

    def _clean_output(self, text: str):
        text = re.sub(r"(http\S+)", "", text)  # remove URLs
        text = re.sub(r"\s+", " ", text)
        return text.strip()
