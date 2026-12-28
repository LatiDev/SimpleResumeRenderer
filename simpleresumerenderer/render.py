#EXT
import jinja2

#INT
from simpleresumerenderer import core

#STD
import subprocess, dataclasses, pathlib, json, tempfile, shutil

ENCODING = "utf-8"

@dataclasses.dataclass
class Resume:
    sidebar_bg_color: str
    title_block_color: str
    content_block_color: str
    qualities: str
    contacts: dict
    skills: list
    about: str
    fullname: str
    job: str
    experiences: list
    trainings: list
    hobbies: list
    photo: str
    photo: str

def latex_escape(s):
    repl = {
        '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_',
        '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}',
        '^': r'\textasciicircum{}', '\\': r'\textbackslash{}',
    }
    return ''.join(repl.get(c, c) for c in str(s))

env = jinja2.Environment(
    block_start_string=r'\BLOCK{',
    block_end_string='}',
    variable_start_string=r'\VAR{',
    variable_end_string='}',
    comment_start_string=r'\#{',
    comment_end_string='}',
    trim_blocks=True,
    autoescape=False,
    loader=jinja2.FileSystemLoader('.'),
)
env.filters['tex'] = latex_escape

def do(request: core.Request) -> pathlib.Path:
    template_txt = request.template_path.read_text(encoding=ENCODING)
    data_json = json.loads(request.data_path.read_text(encoding=ENCODING))

    template = env.from_string(template_txt)
    build = template.render(dataclasses.asdict(Resume(**data_json)))

    with tempfile.TemporaryDirectory() as tmp_dir:
        build_path = pathlib.Path(tmp_dir) / f"{request.template_path.stem}_build.tex"
        shutil.copy(request.photo_path, tmp_dir)

        build_path.write_text(build, encoding=ENCODING)

        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", f"-jobname={request.template_path.stem}", build_path.name],
            cwd=build_path.parent,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
        )

        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", f"-jobname={request.template_path.stem}", build_path.name],
            cwd=build_path.parent,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
        )

        pdf_path = build_path.with_name(f"{request.template_path.stem}.pdf")
        this_path = request.template_path.with_suffix(".pdf")
        shutil.copy(pdf_path, this_path)

    return this_path