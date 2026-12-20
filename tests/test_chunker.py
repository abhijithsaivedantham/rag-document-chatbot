from app.chunker import chunk_text


def rebuild(chunks, overlap):
    return chunks[0] + "".join(c[overlap:] for c in chunks[1:])


def test_short_text_gives_one_chunk():
    assert chunk_text("hello", 10, 2) == ["hello"]


def test_empty_text_gives_empty_list():
    assert chunk_text("", 10, 2) == []


def test_exact_fit_gives_one_chunk():
    assert chunk_text("abcdefghij", 10, 2) == ["abcdefghij"]


def test_known_output_25_chars():
    text = "abcdefghijklmnopqrstuvwxy"  # 25 chars
    assert chunk_text(text, 10, 2) == ["abcdefghij", "ijklmnopqr", "qrstuvwxy"]


def test_no_redundant_tail():
    for n in range(1, 120):
        text = "x" * n
        chunks = chunk_text(text, 10, 2)
        for c in chunks[1:]:
            assert len(c) > 2  # every later chunk adds new text


def test_roundtrip_many_lengths():
    for size, overlap in [(10, 2), (10, 0), (7, 3), (500, 100)]:
        for n in [1, 9, 10, 11, 18, 25, 100, 1000]:
            text = "".join(chr(97 + i % 26) for i in range(n))
            chunks = chunk_text(text, size, overlap)
            assert rebuild(chunks, overlap) == text


def test_defaults():
    assert len(chunk_text("a" * 1200)) == 3  # size=500, overlap=100


def test_bad_arguments_raise():
    bad_calls = [
        ("hello", 0, 0),
        ("hello", -5, 0),
        ("hello", 5, -1),
        ("hello", 5, 5),
        ("hello", 5, 9),
        (None, 5, 1),
    ]
    for args in bad_calls:
        try:
            chunk_text(*args)
        except ValueError:
            continue
        assert False, f"expected ValueError for {args}"