import sys
import json
from importlib.metadata import version, PackageNotFoundError
from pathlib import Path

def inspect_environment(packages):
    result = {"python": sys.version.split()[0],
              "executable": sys.executable,
              "virtual_env": sys.prefix != sys.base_prefix,
              "packages": {}}
    for name in packages:
        try:
            result["packages"][name] = version(name)
        except PackageNotFoundError:
            result["packages"][name] = None
    return result

def main():
    report = inspect_environment(["pip", "fastapi", "openai"])
    path = Path(__file__).resolve().parent / "environment.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
