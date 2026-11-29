"""Check GitHub for a newer OgreMeshViewer release."""

import json
import threading
import urllib.request

API = "https://api.github.com/repos/OGRECave/ogre-meshviewer/releases/latest"
URL = "https://github.com/OGRECave/ogre-meshviewer/releases"


class Updater:

    def __init__(self, current):
        self.current = current
        self.version = None
        self.url = URL
        threading.Thread(target=self._check, daemon=True).start()

    def _check(self):
        try:
            with urllib.request.urlopen(API, timeout=10) as response:
                data = json.load(response)
            tag = str(data.get("tag_name") or "")
            if tuple(map(int, tag.lstrip("vV").split("."))) > tuple(map(int, self.current.split("."))):
                self.version = tag
                self.url = data.get("html_url") or URL
            else:
                self.version = self.current
        except Exception:  # pylint: disable=broad-except,broad-exception-caught
            self.version = self.current
