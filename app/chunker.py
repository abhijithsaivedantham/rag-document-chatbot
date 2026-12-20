def chunk_text(text, size=500, overlap=100):
    """
    Splits the input text into chunks of specified size with a given overlap.
    Returns a list of text chunks.
    """
    chunks=[]
    start = 0
    if text is None:
        raise ValueError("Input text cannot be Empty.")
    if size <= 0:
        raise ValueError("Size must be greater than 0.")            
    if overlap < 0:
        raise ValueError("Overlap must be greater than or equal to 0.") 
    if size <= overlap:
        raise ValueError("Size must be greater than overlap.")
    while start < len(text):
        end = start + size
        chunk = text[start:end]
        chunks.append(chunk)
        if end >= len(text):
            break
        start = start + size - overlap
    return chunks

def main():
    #text = "This is a sample text that will be split into chunks. Each chunk will have a specified size and overlap."
    text = ""
    size = 500
    overlap = 100
    chunks = chunk_text(text, size, overlap)
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1}: {chunk}")

if __name__ == "__main__":
    main()