```bash
cd my_poetry

ls -1 /opt/homebrew/bin/python*

# 1. Initialize Poetry (creates pyproject.toml)
poetry init

# 2. Add dependencies
poetry add requests beautifulsoup4
poetry add pandas 

# 3.run commands
poetry run python my_script.py

# 4. Activate a shell within the project's environment
poetry shell

# 5. install projects dependencies
poetry install

# check poetry env info
poetry env info


# Set different python version

poetry config --list
# look for
virtualenvs.create = false

poetry config virtualenvs.create true

poetry env remove python3

poetry env use /opt/homebrew/bin/python3.12

poetry env info
```
