from transformers import AutoTokenizer

# the tokenizer of our fixed embedding model (used only for counting tokens)
tokenizer = AutoTokenizer.from_pretrained("BAAI/bge-base-en-v1.5")


def fixed_size_chunks(doc, size=256, overlap=0.1):
    text = doc["text"]

    # split into tokens and remember which characters each token covers
    enc = tokenizer(text, add_special_tokens=False, return_offsets_mapping=True)
    offsets = enc["offset_mapping"]

    # how far the window moves each time (256 * 0.9 = 230 tokens)
    step = max(1, int(size * (1 - overlap)))

    chunks = []
    for i in range(0, len(offsets), step):
        window = offsets[i:i + size]      # take up to 256 tokens
        start = window[0][0]              # first character of the chunk
        end = window[-1][1]               # last character of the chunk
        chunks.append({
            "doc_id": doc["doc_id"],
            "doc_type": doc["doc_type"],
            "start": start,
            "end": end,
            "text": text[start:end],
        })
        if i + size >= len(offsets):      # reached the end of the document
            break
    return chunks