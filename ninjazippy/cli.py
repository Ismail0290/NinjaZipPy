import argparse
from .core import zip_paths, unzip_archive

def main():
    parser = argparse.ArgumentParser(prog="ninjazippy", description="NinjaZipPy - simple 7z zip/unzip utility")
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    pzip = subparsers.add_parser("zip", help="Zip files/folders into a .7z archive")
    pzip.add_argument("paths", nargs="+", help="Files or folders to include")
    pzip.add_argument("-o", "--output", required=True, help="Output archive path (e.g., archive.7z)")

    punzip = subparsers.add_parser("unzip", help="Extract a .7z archive")
    punzip.add_argument("archive", help="Path to archive.7z")
    punzip.add_argument("-d", "--dest", required=True, help="Destination folder")
    punzip.add_argument("-p", "--password", default=None, help="Archive password (if any)")

    args = parser.parse_args()
    if args.cmd == "zip":
        zip_paths(args.paths, args.output)
        print(f"Created {args.output}")
    elif args.cmd == "unzip":
        unzip_archive(args.archive, args.dest, password=args.password)
        print(f"Extracted {args.archive} -> {args.dest}")

if __name__ == "__main__":
    main()
