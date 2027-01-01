# This file is part of Migros Magazin Solver (https://github.com/melusc/migros-magazin-solver)
# Copyright (C) 2026  Luca Schnellmann <oss@lusc.ch>

# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

from os import environ
from pathlib import Path
import json

env_path = Path(__file__).parent / '.env.json'

env_json = {}
if env_path.exists():
	with env_path.open() as f:
		env_json = json.load(f)

env_combined = {**env_json, **environ}

bind = env_combined.get("BIND", "127.0.0.1:3000")

_state_directory = env_combined.get("STATE_DIRECTORY")
wordlist_directory = (
	Path(_state_directory)
	if _state_directory
	else Path(__file__).parent / ".wordlists-german"
)

__all__ = ("bind", "wordlist_directory")
