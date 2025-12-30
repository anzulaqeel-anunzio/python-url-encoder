# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from converter.core import UrlTool

def main():
    parser = argparse.ArgumentParser(description="URL Encoder/Decoder")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Encode
    enc_parser = subparsers.add_parser("encode", help="Percent-encode a string")
    enc_parser.add_argument("text", help="Text to encode")
    enc_parser.add_argument("--plus", "-p", action="store_true", help="Use '+' for spaces instead of '%20'")

    # Decode
    dec_parser = subparsers.add_parser("decode", help="Decode a URL-encoded string")
    dec_parser.add_argument("text", help="Text to decode")
    dec_parser.add_argument("--plus", "-p", action="store_true", help="Handle '+' as spaces")

    args = parser.parse_args()

    if args.command == "encode":
        if args.plus:
            print(UrlTool.encode_plus(args.text))
        else:
            print(UrlTool.encode(args.text))
    elif args.command == "decode":
        if args.plus:
            print(UrlTool.decode_plus(args.text))
        else:
            print(UrlTool.decode(args.text))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
