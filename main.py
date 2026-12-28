#EXT

#INT
import render, core

#STD
import pathlib, argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-template")
    parser.add_argument("-data")
    parser.add_argument("-photo")

    args = parser.parse_args()

    template_path = pathlib.Path(args.template)
    data_path = pathlib.Path(args.data)
    photo_path = pathlib.Path(args.photo)

    request = core.Request(template_path, data_path, photo_path)

    render.do(request)