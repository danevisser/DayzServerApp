import os
import shlex
import subprocess
import threading
import time
import psutil


class ServerManager:
    def __init__(self, server_path: str):
        self.server_path = server_path
        self.process = None
        self.lock = threading.Lock()

    def start(self, args=None):
        with self.lock:
            if self.process and self.process.poll() is None:
                return False, "Already running"
            if not os.path.exists(self.server_path):
                return False, f"Server executable not found: {self.server_path}"
            cmd = [self.server_path]
            if args:
                if isinstance(args, str):
                    cmd += shlex.split(args)
                else:
                    cmd += list(args)
            try:
                self.process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                return True, "Started"
            except Exception as e:
                return False, str(e)

    def stop(self, timeout=10):
        with self.lock:
            if not self.process:
                return False, "Not running"
            try:
                proc = psutil.Process(self.process.pid)
                proc.terminate()
                try:
                    proc.wait(timeout=timeout)
                except psutil.TimeoutExpired:
                    proc.kill()
                return True, "Stopped"
            except Exception as e:
                return False, str(e)

    def status(self):
        with self.lock:
            if not self.process:
                return {"running": False}
            alive = self.process.poll() is None
            return {"running": alive, "pid": getattr(self.process, "pid", None)}

    def get_stats(self):
        # Placeholder stats. In practice parse server RPT/logs or query via RCON if available.
        status = self.status()
        return {
            "running": status.get("running", False),
            "pid": status.get("pid"),
            "players": None,
            "fps": None,
        }
