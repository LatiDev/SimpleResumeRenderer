#EXT

#INT

#STD
import dataclasses, pathlib

@dataclasses.dataclass
class Request:
    template_path: pathlib.Path
    data_path: pathlib.Path
    photo_path: pathlib.Path