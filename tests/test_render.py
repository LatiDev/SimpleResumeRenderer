#EXT
import pytest

#INT
import render, core

#STD
import json, pathlib, runpy, shutil, subprocess, sys

ROOT_PATH = pathlib.Path(__file__).parent.parent
ASSETS_PATH = ROOT_PATH / "assets"
TEMPLATE_NAME = "resume.tex"
DATA_NAME = "resume.json"
PHOTO_NAME = "photo-resume.jpg"

@pytest.fixture
def request_in_tmp(tmp_path: pathlib.Path) -> core.Request:
    shutil.copytree(ASSETS_PATH, tmp_path, ignore=shutil.ignore_patterns("*.pdf"), dirs_exist_ok=True)
    return core.Request(tmp_path / TEMPLATE_NAME, tmp_path / DATA_NAME, tmp_path / PHOTO_NAME)

def load_data() -> dict:
    return json.loads((ASSETS_PATH / DATA_NAME).read_text(encoding=render.ENCODING))

@pytest.mark.parametrize("raw, escaped", [
    ("&", r"\&"),
    ("%", r"\%"),
    ("$", r"\$"),
    ("#", r"\#"),
    ("_", r"\_"),
    ("{", r"\{"),
    ("}", r"\}"),
    ("~", r"\textasciitilde{}"),
    ("^", r"\textasciicircum{}"),
    ("\\", r"\textbackslash{}"),
    ("Développeuse Créative", "Développeuse Créative"),
])
def test_latex_escape(raw: str, escaped: str) -> None:
    assert render.latex_escape(raw) == escaped

def test_resume_accepts_generic_data() -> None:
    data: dict = load_data()

    assert render.Resume(**data).fullname == data["fullname"]

def test_resume_rejects_missing_key() -> None:
    data: dict = load_data()
    del data["fullname"]

    with pytest.raises(TypeError):
        render.Resume(**data)

def test_do_fills_template(request_in_tmp: core.Request, monkeypatch: pytest.MonkeyPatch) -> None:
    photo_path: pathlib.Path = request_in_tmp.photo_path.rename(request_in_tmp.photo_path.with_name("my_photo.jpg"))
    request_in_tmp.photo_path = photo_path
    data: dict = load_data()
    data["photo"] = photo_path.name
    request_in_tmp.data_path.write_text(json.dumps(data), encoding=render.ENCODING)

    builds: list = []
    photos: list = []

    def fake_run(command: list, cwd: pathlib.Path, **kwargs: object) -> None:
        builds.append((cwd / command[-1]).read_text(encoding=render.ENCODING))
        photos.append((cwd / "my_photo.jpg").read_bytes())
        (cwd / "resume.pdf").write_bytes(b"%PDF")

    monkeypatch.setattr(subprocess, "run", fake_run)

    pdf_path: pathlib.Path = render.do(request_in_tmp)

    assert pdf_path == request_in_tmp.template_path.with_suffix(".pdf")
    assert pdf_path.exists()
    assert photos[-1] == request_in_tmp.photo_path.read_bytes()
    assert "Jane Doe" in builds[-1]
    assert "{my_photo.jpg}" in builds[-1]
    assert r"Acme \& Co" in builds[-1]
    assert r"100\% pour les tests" in builds[-1]
    assert r"Projet\_Démo" in builds[-1]
    assert r"C\# / F\#" in builds[-1]
    assert r"\VAR{" not in builds[-1]
    assert r"\BLOCK{" not in builds[-1]

def test_main_builds_request(monkeypatch: pytest.MonkeyPatch) -> None:
    requests: list = []
    monkeypatch.setattr(render, "do", requests.append)
    monkeypatch.setattr(sys, "argv", ["main.py", "-template", TEMPLATE_NAME, "-data", DATA_NAME, "-photo", PHOTO_NAME])

    runpy.run_path(str(ROOT_PATH / "main.py"), run_name="__main__")

    assert requests == [core.Request(pathlib.Path(TEMPLATE_NAME), pathlib.Path(DATA_NAME), pathlib.Path(PHOTO_NAME))]

@pytest.mark.skipif(shutil.which("pdflatex") is None, reason="pdflatex is not installed")
def test_do_builds_pdf(request_in_tmp: core.Request) -> None:
    pdf_path: pathlib.Path = render.do(request_in_tmp)

    assert pdf_path.read_bytes().startswith(b"%PDF")
