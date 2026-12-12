# pptx2pdf

A lightweight command-line tool in Python that converts `.pptx` and `.ppt` slides—individually or in bulk—into `.pdf` files using **LibreOffice** in headless mode. It preserves slide layouts, tables, charts, and embedded graphics far more faithfully than pure-Python slide parsers.

## Prerequisites

1. **Python 3.8+** (uses only the Python standard library—no `pip install` needed).
2. **LibreOffice** installed on your system:
   - **macOS (Homebrew):**
     ```bash
     brew install --cask libreoffice
     ```
   - **Ubuntu / Debian:**
     ```bash
     sudo apt update && sudo apt install -y libreoffice
     ```
   - **Fedora / RHEL:**
     ```bash
     sudo dnf install libreoffice
     ```
   - **Windows:**
     Download and install from [libreoffice.org](https://www.libreoffice.org/), then add the `program` folder (typically `C:\Program Files\LibreOffice\program`) to your system `PATH` if it is not detected automatically.

## Installation

### Option 1: Install globally as a command (macOS / Linux)

```bash
git clone https://github.com/tamermatar/pptx2pdf.git
cd pptx2pdf
chmod +x pptx2pdf.py
sudo mv pptx2pdf.py /usr/local/bin/pptx2pdf
```

### Option 2: Run directly from the repository

```bash
git clone https://github.com/tamermatar/pptx2pdf.git
cd pptx2pdf
python3 pptx2pdf.py --help
```

## Usage

```text
pptx2pdf <input> [-o OUTPUT] [-h]
```

### Arguments & Options

| Flag / Argument | Description |
| :--- | :--- |
| `input` | Path to a single `.pptx`/`.ppt` file **or** a directory containing presentations. |
| `-o`, `--output` | Output directory for generated `.pdf` files. Defaults to the input file's directory (or the input directory itself in batch mode). Created automatically if it does not exist. |
| `-h`, `--help` | Show usage help and exit. |

### Examples

**Convert a single presentation (output saved alongside the input file):**
```bash
pptx2pdf lecture-01.pptx
```

**Convert a single presentation into a custom output folder:**
```bash
pptx2pdf lecture-01.pptx -o ./build/pdfs
```

**Batch-convert all `.pptx` and `.ppt` files in a folder (non-recursive):**
```bash
pptx2pdf ./slides -o ./exported-pdfs
```

**Run on Windows (PowerShell or Command Prompt):**
```powershell
python pptx2pdf.py .\slides\deck.pptx -o .\out
```

## How It Works

1. Searches standard binary names and installation paths (`libreoffice`, `soffice`, macOS `/Applications/LibreOffice.app/...`, and standard Windows install directories).
2. Runs LibreOffice with `--headless --convert-to pdf --outdir <output_dir> <file>` in a subprocess for each matched presentation.
3. Writes `<filename>.pdf` into the target output directory and logs `[OK]` or `[FAIL]` per file.

## Troubleshooting

- **`LibreOffice not found` error:** Verify LibreOffice is installed and `soffice` or `libreoffice` works in your shell (`soffice --version`). On Windows, confirm `C:\Program Files\LibreOffice\program` is in `PATH`.
- **Missing or substituted fonts in PDFs:** LibreOffice renders slides using fonts installed on the host machine. Install the presentation's fonts (or common metric-compatible fonts like Liberation/Carlito on Linux) before converting.
- **Directory conversion skips subfolders:** Batch mode scans top-level files in `input` rather than recursing into subdirectories. Pass a specific folder path or run per subfolder as needed.
- **Locked/open files:** Close open presentations in LibreOffice or PowerPoint if a file is locked or fails to read cleanly.

## Contributing

Issues and pull requests are welcome—whether for bug fixes, recursive folder support, or cross-platform polish.

