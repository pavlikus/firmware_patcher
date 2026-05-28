import argparse
import sys
from pathlib import Path
from typing import Iterator


def bin_to_hex(filename: str, bytes_per_line: int = 16) -> Iterator[str]:
    with open(filename, "rb") as f:
        offset = 0
        while True:
            chunk = f.read(bytes_per_line)
            if not chunk:
                break

            hex_values = " ".join(f"{b:02x}" for b in chunk)

            yield f"{offset:08x}: {hex_values}"
            offset += len(chunk)


def make_a_patch(
        original_bin_filename: str,
        modified_bin_filename: str,
        patch_filename: str = "hexdump.patch"
) -> None:
    original_bin= bin_to_hex(original_bin_filename)
    modified_bin = bin_to_hex(modified_bin_filename)
    output = []

    for original, modified in zip(original_bin, modified_bin):
        if original != modified:
            output.append(f"< {original}")
            output.append(f"> {modified}")

    with open(patch_filename, "w") as f:
        f.write("\n".join(output))


def hex_to_bin(data: Iterator[str], filename: str) -> None:
    with open(filename, 'wb') as f:
        for line in data:
            clear_hex = "".join(line.split()[1:])
            f.write(bytes.fromhex(clear_hex))


def patch_filename_to_dict(patch_filename: str) -> dict[str, str]:
    output = {}

    with open(patch_filename, "r") as f:
        for line in f:
            if line.strip().startswith(">"):
                _, _address, *data = line.split()
                address = _address[:-1]
                output[address] = " ".join(data)
    return output

def __apply_patch(
        original_bin_filename: str,
        patch_filename: str = "hexdump.patch"
) -> Iterator[str]:
    original_bin = bin_to_hex(original_bin_filename)
    patch_data = patch_filename_to_dict(patch_filename)

    for original in original_bin:
        _address, *data = original.split()
        address = _address[:-1]
        if address in patch_data:
            yield f"{address}: {patch_data[address]}"
        else:
            yield original


def apply_patch(
        original_bin_filename: str,
        patch_filename: str = "hexdump.patch",
        patched_filename: str = "output.bin",
) -> None:
    data = __apply_patch(original_bin_filename, patch_filename)
    hex_to_bin(data, patched_filename)


def __file_checker(filename: str) -> None:
    file_path = Path(filename)
    if not file_path.is_file():
        print(f"File '{file_path}' does not exist")
        sys.exit(72)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A simple firmware patcher.")
    parser.add_argument(
        "-m",
        "--make_patch",
        nargs=3,
        metavar=('ORIGINAL', 'MODIFIED', 'OUTPUT'),
        type=str,
        help="Make a patch.",
    )
    parser.add_argument(
        "-a",
        "--apply_patch",
        nargs=3,
        metavar=('ORIGINAL', 'PATCH', 'OUTPUT'),
        type=str,
        help="Apply a patch.",
    )
    args = parser.parse_args()

    if args.make_patch:
        for arg in args.make_patch[:2]:
            __file_checker(arg)

        make_a_patch(*args.make_patch)

    if args.apply_patch:
        for arg in args.apply_patch[:2]:
            __file_checker(arg)

        apply_patch(*args.apply_patch)


