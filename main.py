"""Sum the squares of the even integers in one input line.

The grader supplies a single ``<id>.in`` file in the input directory and
expects ``<id>.out`` in the output directory.  Integers may have up to
1,000 digits, so all arithmetic uses Python's exact integers.  Parity is
read from the final decimal digit before conversion, which lets odd
values -- including very large odd values -- be skipped without paying
to convert them.
"""

import os


EVEN_LAST_BYTES = frozenset((48, 50, 52, 54, 56))  # '0', '2', '4', '6', '8'


def even_square_sum(data):
    """Return the exact sum of squares of even integers in ``data``.

    ``data`` is the raw bytes of the input line.  Splitting on arbitrary
    whitespace accepts the specified single-space layout as well as a
    missing final newline or other harmless whitespace variation.
    """
    # A leading byte-order mark is not part of the first integer.
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]

    total = 0
    # Some inputs repeat the same values thousands of times.  Caching
    # each distinct even token's square avoids reconverting and
    # re-squaring it; the cap keeps memory bounded on inputs where
    # almost every value is distinct.
    squares = {}
    for token in data.split():
        # The last byte is always a decimal digit for a valid integer,
        # even when a minus sign precedes the digits.  Negative even
        # integers therefore pass this test and square to a positive
        # value, while zero contributes nothing.
        if token[-1] in EVEN_LAST_BYTES:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                if len(squares) < 65536:
                    squares[token] = square
            total += square
    return total


def clear_children(directory):
    """Remove entries inside ``directory`` without removing it itself.

    The output directory may be a bind mount in the grader, so removing
    the directory itself would fail; only its children are cleared.
    """
    if not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
        return
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            # Unexpected nested content: remove its children first,
            # then the now-empty nested directory.
            clear_children(path)
            os.rmdir(path)
        else:
            os.unlink(path)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(
        name for name in os.listdir(input_dir) if name.endswith(".in")
    )
    if not names:
        # No case file was supplied; there is nothing to answer.
        return

    clear_children(output_dir)

    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = even_square_sum(data)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(str(answer).encode("ascii"))
            handle.write(b"\n")


if __name__ == "__main__":
    main()
