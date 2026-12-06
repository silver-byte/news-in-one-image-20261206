"""
Main entry point for the ops-news-1206 make.fun artwork distribution.
Copies the canonical entry.png to the specified output directory with validation.
"""

import os
import sys
from pathlib import Path

def copy_entry(src: Path, dst: Path) -> int:
    """Copies src entry.png to dst with PNG header validation and 644 permissions."""
    if not src.exists():
        print(f"Error: source entry.png not found at {src}", file=sys.stderr)
        sys.exit(1)

    data = src.read_bytes()
    if len(data) < 8 or data[:8] != b'\x89PNG\r\n\x1a\n':
        print("Error: Invalid PNG header", file=sys.stderr)
        sys.exit(1)

    dst.write_bytes(data)
    os.chmod(dst, 0o644)
    return len(data)

def main():
    repo_dir = Path(__file__).resolve().parent
    src_path = repo_dir / "entry.png"

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(output_dir_env) if output_dir_env else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    dest_path = output_dir / "entry.png"
    byte_count = copy_entry(src_path, dest_path)
    print(byte_count)

if __name__ == "__main__":
    main()
