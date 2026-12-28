#EXT

#INT
from simpleresumerenderer import render, Request

#STD
import pathlib, argparse

def main() -> None:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument("-template", required=True)
    parser.add_argument("-data", required=True)
    parser.add_argument("-photo", required=True)

    args: argparse.Namespace = parser.parse_args()

    request: Request = Request(pathlib.Path(args.template), pathlib.Path(args.data), pathlib.Path(args.photo))

    render.do(request)

if __name__ == "__main__":
    main()
