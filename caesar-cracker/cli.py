import argparse
from caesar import encrypt, decrypt
from analyzer import crack

def main():
    parser = argparse.ArgumentParser(description="Caesar cipher cryptanalysis tool")
    sub = parser.add_subparsers(dest="command", required=True)

    enc = sub.add_parser("encrypt")
    enc.add_argument("text")
    enc.add_argument("--key", type=int, required=True)

    dec = sub.add_parser("decrypt")
    dec.add_argument("text")
    dec.add_argument("--key", type=int, required=True)

    crk = sub.add_parser("crack")
    crk.add_argument("text")
    crk.add_argument("--top", type=int, default=5)

    args = parser.parse_args()

    if args.command == "encrypt":
        print(encrypt(args.text, args.key))
    elif args.command == "decrypt":
        print(decrypt(args.text, args.key))
    elif args.command == "crack":
        results = crack(args.text)
        print(f"Top {args.top} candidates:\n")
        for rank, (key, plaintext, score) in enumerate(results[:args.top], 1):
            print(f"{rank}. Key {key:2d} | score {score:.4f} | {plaintext}")

if __name__ == "__main__":
    main()