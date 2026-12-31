import copy
import json
import os
import time
from os import path
from krita import Krita

def resource_dir():
    """Krita's resource folder."""
    if hasattr(Krita, 'getAppDataLocation'):
        return Krita.getAppDataLocation()
    # Krita 5.0 can't tell, but the plugin is installed in <resources>/pykrita
    return path.dirname(path.dirname(path.dirname(path.abspath(__file__))))

class json_class:
    # Not in the plugin's own folder: Krita deletes that folder when the plugin is installed again
    _json_path = path.join(resource_dir(), 'bettertoolbox', 'data.json')
    # Where the settings were up to v1.3.0
    _old_json_path = path.join(path.dirname(path.realpath(__file__)), 'data.json')
    _cached_data = None

    def __init__(self):
        self.load_if_needed()

    @classmethod
    def load_if_needed(cls):
        if cls._cached_data is not None:
            return
        cls._cached_data = {}
        for json_path in (cls._json_path, cls._old_json_path):
            try:
                with open(json_path, 'r', encoding='utf-8-sig') as f:
                    data = json.load(f)
            except FileNotFoundError:
                continue
            except ValueError:
                # Unreadable settings (bad JSON or encoding): set the file aside rather than
                # silently overwriting it with defaults on the next save
                try:
                    os.replace(json_path, json_path + '.corrupt')
                except OSError:
                    pass
                continue
            except OSError:
                return
            if isinstance(data, dict):
                cls._cached_data = data
            break
        if cls._cached_data and json_path == cls._old_json_path:
            try:
                cls().dumpJSON()
            except OSError:
                pass  # the settings are loaded; the next save tries again

    def loadJSON(self):
        json_class.load_if_needed()
        # Deep copy: callers edit nested presets/custom_tools before saving
        return copy.deepcopy(json_class._cached_data)

    def get(self, key, default=None):
        """One setting, without the cost of copying all presets."""
        json_class.load_if_needed()
        return copy.deepcopy(json_class._cached_data.get(key, default))

    def look(self, preset=None):
        """All settings, with the size, layout, color and place of one preset (the active one by default).

        What a preset has not saved itself comes from the settings that all presets shared up to v1.3.0.
        """
        data = self.loadJSON()
        return {**data, **data.get("preset_looks", {}).get(preset or data.get("active_preset", "Default"), {})}

    def update_dict(self, new_data=None):
        json_class.load_if_needed()
        json_class._cached_data.update(copy.deepcopy(new_data or {}))
        self.dumpJSON()

    def dumpJSON(self):
        json_class.load_if_needed()
        text = json.dumps(json_class._cached_data, sort_keys=True, indent=4)
        # Write to a temp file and swap it in, so a crash mid-write can't leave an empty data.json
        tmp_path = self._json_path + '.tmp'
        os.makedirs(path.dirname(self._json_path), exist_ok=True)
        with open(tmp_path, 'w', encoding='utf-8') as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        for attempt in range(5):
            try:
                os.replace(tmp_path, self._json_path)
                return
            except PermissionError:
                # Windows: antivirus/indexer can briefly hold the target open
                if attempt == 4:
                    raise
                time.sleep(0.05)
