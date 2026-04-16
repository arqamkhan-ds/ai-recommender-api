import os
import subprocess
import sys


def launch_streamlit_app() -> int:
    app_path = os.path.join(os.path.dirname(__file__), "streamlit_app.py")
    if not os.path.exists(app_path):
        raise FileNotFoundError(f"Streamlit app not found: {app_path}")

    try:
        import streamlit.web.cli as stcli
        sys.argv = ["streamlit", "run", app_path]
        return stcli.main()
    except Exception:
        return subprocess.call([sys.executable, "-m", "streamlit", "run", app_path])


if __name__ == "__main__":
    exit_code = launch_streamlit_app()
    sys.exit(exit_code)