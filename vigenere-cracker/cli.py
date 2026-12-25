import argparse
from vigenere import encrypt, decrypt
from analyzer import crack

def main():
    parser = argparse.ArgumentParser(description="Vigenere cipher cryptanalysis tool")
    sub = parser.add_subparsers(dest="command", required=True)

    enc = sub.add_parser("encrypt")
    enc.add_argument("text")
    enc.add_argument("--key", required=True)

    dec = sub.add_parser("decrypt")
    dec.add_argument("text")
    dec.add_argument("--key", required=True)

    crk = sub.add_parser("crack")
    crk.add_argument("text")
    crk.add_argument("--max-len", type=int, default=20)

    args = parser.parse_args()

    if args.command == "encrypt":
        print(encrypt(args.text, args.key))
    elif args.command == "decrypt":
        print(decrypt(args.text, args.key))
    elif args.command == "crack":
        key, plaintext, key_len, ioc = crack(args.text, args.max_len)
        print("Top IoC candidates (key_len, avg IoC):")
        for k, v in ioc[:5]:
            print(f"  len {k:2d} | IoC {v:.4f}")
        print(f"\nRecovered key length: {key_len}")
        print(f"Recovered key:        {key}")
        print(f"Plaintext:            {plaintext}")

if __name__ == "__main__":
    main()