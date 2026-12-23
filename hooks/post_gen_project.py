from pathlib import Path

if "{{ cookiecutter.include_sbom_workflow }}" != "True":
    Path(".github/workflows/sbom.yml").unlink()
