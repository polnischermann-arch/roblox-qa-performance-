🛡️ Roblox QA & Performance

A specialised Claude AI Skill and Python toolkit for Roblox quality assurance, security reviews, debugging and performance optimisation.

Seven Specialists

Specialist	Responsibility
🐛 Bug Hunter	Finds bugs and broken mechanics
🔐 Security Engineer	Reviews vulnerabilities
⚡ Performance Engineer	Optimises performance
🌐 Multiplayer Engineer	Reviews networking
📱 Compatibility Engineer	Checks device support
🧊 Blender Asset Engineer	Reviews 3D assets
🎯 QA Director	Coordinates the entire process

Features

* Luau heuristic scanning
* Project file auditing
* Security reviews
* Performance reviews
* Multiplayer test planning
* Blender asset pipeline checks
* Structured QA reports
* Automated Python tests

Requirements

* Python 3.10+
* Roblox Studio for actual game testing
* Blender for direct 3D asset inspection

Run the scanner

python scripts/roblox_qa.py path/to/project

Run the project auditor

python scripts/project_audit.py path/to/project

Run automated tests

python -m unittest discover -s tests -v

Important limitations

The Python scanner uses heuristic pattern matching. It is not a full Luau parser and cannot execute Roblox games, inspect live servers or prove that a vulnerability exists.

Actual gameplay testing must be performed in Roblox Studio.

Philosophy

Find problems before players do.