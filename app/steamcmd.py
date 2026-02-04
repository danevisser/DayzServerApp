import subprocess
import shutil
from typing import Tuple


def steamcmd_available() -> bool:
    return shutil.which("steamcmd") is not None


def download_workshop_item(appid: int, itemid: int, install_dir: str) -> Tuple[bool, str]:
    """Use SteamCMD to download a workshop item. Requires steamcmd in PATH.

    Returns (success, output).
    """
    if not steamcmd_available():
        return False, "steamcmd not found in PATH"
    # This uses the workshop_download_item command. Some versions require +login anonymous.
    cmd = [
        "steamcmd",
        "+login",
        "anonymous",
        "+workshop_download_item",
        str(appid),
        str(itemid),
        "+quit",
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        out = proc.stdout + proc.stderr
        return (proc.returncode == 0), out
    except Exception as e:
        return False, str(e)
