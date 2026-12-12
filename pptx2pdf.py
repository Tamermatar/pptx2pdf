#!/usr/bin/env python3
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def find_libreoffice() -> str:
    """Locate the LibreOffice binary across macOS, Linux, and Windows."""
    candidates = [
        "libreoffice",
        "soffice",
        "/Applications/LibreOffice.app/Contents/MacOS/soffice",
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
    ]
    for candidate in candidates:
        path = shutil.which(candidate) or (candidate if os.path.isfile(candidate) else None)
        if path:
            return path
    raise FileNotFoundError(
        "LibreOffice not found. Please install LibreOffice and ensure it is in your PATH."
    )


def convert_file(soffice_bin: str, input_path: Path, output_dir: Path) -> Path:
    """Convert a single PPTX file to PDF using LibreOffice headless mode."""
    cmd = [
        soffice_bin,
        "--headless",
        "--convert-to",
        "pdf",
        "--outdir",
        str(output_dir),
        str(input_path),
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"Conversion failed for {input_path.name}:\n{result.stderr.strip()}")

    return output_dir / f"{input_path.stem}.pdf"


def main():
    parser = argparse.ArgumentParser(
        description="Convert PPTX files or directories of PPTX files to PDF."
    )
    parser.add_argument(
        "input",
        type=Path,
        help="Path to a .pptx file or a directory containing .pptx files",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output directory (defaults to the same directory as the input)",
    )
    args = parser.parse_args()

    input_path: Path = args.input.resolve()
    if not input_path.exists():
        print(f"Error: '{input_path}' does not exist.", file=sys.stderr)
        sys.exit(1)

    try:
        soffice_bin = find_libreoffice()
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    # Collect target files
    if input_path.is_file():
        if input_path.suffix.lower() not in {".pptx", ".ppt"}:
            print("Error: Input file must be a .pptx or .ppt file.", file=sys.stderr)
            sys.exit(1)
        files = [input_path]
        default_out = input_path.parent
    else:
        files = sorted(
            p for p in input_path.iterdir() if p.is_file() and p.suffix.lower() in {".pptx", ".ppt"}
        )
        default_out = input_path
        if not files:
            print(f"No .pptx or .ppt files found in '{input_path}'.")
            sys.exit(0)

    output_dir: Path = args.output.resolve() if args.output else default_out
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Converting {len(files)} file(s)...")
    for file in files:
        try:
            pdf_path = convert_file(soffice_bin, file, output_dir)
            print(f"  [OK] {file.name} -> {pdf_path}")
        except RuntimeError as e:
            print(f"  [FAIL] {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
