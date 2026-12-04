import jinja2
import subprocess, dataclasses, pathlib, json, argparse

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

def latex_escape(s):
    repl = {
        '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_',
        '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}',
        '^': r'\textasciicircum{}', '\\': r'\textbackslash{}',
    }
    return ''.join(repl.get(c, c) for c in str(s))

if __name__ == "__main__":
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

    parser = argparse.ArgumentParser()
    parser.add_argument("-template")
    parser.add_argument("-data")

    args = parser.parse_args()

    template_path = pathlib.Path(args.template)
    data_path = pathlib.Path(args.data)

    template_txt = template_path.read_text(encoding="utf-8")
    data_json = json.loads(data_path.read_text(encoding="utf-8"))

    template = env.from_string(template_txt)
    build = template.render(dataclasses.asdict(Resume(**data_json)))

    build_path = template_path.with_name(template_path.stem + "_build.tex")
    build_path.write_text(build, encoding="utf-8")

    subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", f"-jobname={template_path.stem}", build_path.name],
        cwd=build_path.parent,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        errors="replace",
    )

    subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", f"-jobname={template_path.stem}", build_path.name],
        cwd=build_path.parent,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        errors="replace",
    )