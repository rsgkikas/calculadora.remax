import streamlit.web.cli as stcli
import os, sys

def resolve_path(path):
    return os.path.abspath(path)

if __name__ == "__main__":
    # IMPORTANTE: Garante que o nome aqui coincide com o ficheiro acima
    filename = resolve_path("app.py")

    sys.argv = [
        "streamlit",
        "run",
        filename,
        "--global.developmentMode=false",
    ]
    sys.exit(stcli.main())