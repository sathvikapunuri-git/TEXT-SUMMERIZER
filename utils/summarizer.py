from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

def generate_summary(text):
    parser = PlaintextParser.from_string(
        text,
        Tokenizer("english")
    )

    summarizer = TextRankSummarizer()

    summary_sentences = summarizer(
        parser.document,
        3
    )

    summary = " ".join(
        str(sentence)
        for sentence in summary_sentences
    )

    return summary