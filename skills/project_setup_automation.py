"""
Project Setup Automation Skill for Claude Code
Daily Workflow Skill #2

This skill helps automate common project setup tasks like creating directory structures,
generating configuration files, and initializing project components.
"""

import os
from pathlib import Path


def SKILL_project_setup_create_structure(project_name, structure_config=None):
    """
    Creates a standard project directory structure.

    Args:
        project_name (str): Name of the project
        structure_config (dict): Custom directory structure configuration

    Returns:
        list: List of created directories
    """
    if structure_config is None:
        # Default structure for a FastAPI project
        structure_config = {
            'src': ['models', 'routes', 'database', 'utils'],
            'tests': ['unit', 'integration', 'fixtures'],
            'docs': [],
            'config': [],
            '.github': ['workflows']
        }

    created_dirs = []

    # Create main project directory
    main_dir = Path(project_name)
    main_dir.mkdir(exist_ok=True)
    created_dirs.append(str(main_dir))

    # Create subdirectories
    for dir_name, subdirs in structure_config.items():
        parent_dir = main_dir / dir_name
        parent_dir.mkdir(exist_ok=True)
        created_dirs.append(str(parent_dir))

        for subdir in subdirs:
            child_dir = parent_dir / subdir
            child_dir.mkdir(exist_ok=True)
            created_dirs.append(str(child_dir))

    return created_dirs


def SKILL_project_setup_generate_config_files(project_path, config_types=None):
    """
    Generates common configuration files for a project.

    Args:
        project_path (str): Path to the project directory
        config_types (list): List of config files to generate

    Returns:
        dict: Status of generated files
    """
    if config_types is None:
        config_types = ['requirements', 'gitignore', 'readme', 'dockerfile', 'pyproject']

    project_path = Path(project_path)
    results = {}

    if 'requirements' in config_types:
        req_content = """fastapi==0.104.1
sqlmodel==0.0.16
uvicorn==0.24.0
pytest==7.4.3
httpx==0.25.2
python-multipart==0.0.6
"""
        req_file = project_path / "requirements.txt"
        req_file.write_text(req_content)
        results['requirements.txt'] = "created"

    if 'gitignore' in config_types:
        gitignore_content = """__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
venv/
env/
ENV/
.venv/
.env/
.pytest_cache/
.coverage
htmlcov/
.vscode/
.idea/
.DS_Store
"""
        gitignore_file = project_path / ".gitignore"
        gitignore_file.write_text(gitignore_content)
        results['.gitignore'] = "created"

    if 'readme' in config_types:
        readme_content = f"""# {project_path.name}

## Description
A brief description of the project goes here.

## Setup
```bash
pip install -r requirements.txt
```

## Running the application
```bash
uvicorn src.main:app --reload
```

## Running tests
```bash
pytest
```
"""
        readme_file = project_path / "README.md"
        readme_file.write_text(readme_content)
        results['README.md'] = "created"

    if 'dockerfile' in config_types:
        dockerfile_content = """FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
        dockerfile = project_path / "Dockerfile"
        dockerfile.write_text(dockerfile_content)
        results['Dockerfile'] = "created"

    if 'pyproject' in config_types:
        pyproject_content = """[tool.poetry]
name = "project-name"
version = "0.1.0"
description = ""
authors = ["Your Name <you@example.com>"]

[tool.poetry.dependencies]
python = "^3.11"
fastapi = "^0.104.1"
sqlmodel = "^0.0.16"
uvicorn = "^0.24.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.3"
httpx = "^0.25.2"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
"""
        pyproject_file = project_path / "pyproject.toml"
        pyproject_file.write_text(pyproject_content)
        results['pyproject.toml'] = "created"

    return results


def SKILL_project_setup_create_virtual_env(project_path, env_name="venv"):
    """
    Generates commands to create and activate a virtual environment.

    Args:
        project_path (str): Path to the project directory
        env_name (str): Name of the virtual environment

    Returns:
        dict: Commands for different operating systems
    """
    project_path = Path(project_path)

    commands = {
        'windows': [
            f"cd {project_path}",
            f"python -m venv {env_name}",
            f"{env_name}\\Scripts\\activate",
            "pip install --upgrade pip",
            "pip install -r requirements.txt"
        ],
        'macos_linux': [
            f"cd {project_path}",
            f"python3 -m venv {env_name}",
            f"source {env_name}/bin/activate",
            "pip install --upgrade pip",
            "pip install -r requirements.txt"
        ]
    }

    return commands


def SKILL_project_setup_initialize_git_repo(project_path, initial_commit_msg="Initial commit"):
    """
    Generates commands to initialize a git repository.

    Args:
        project_path (str): Path to the project directory
        initial_commit_msg (str): Message for the initial commit

    Returns:
        list: Git initialization commands
    """
    commands = [
        f"cd {project_path}",
        "git init",
        "git add .",
        f'git commit -m "{initial_commit_msg}"',
        "# Set up a remote repository:",
        "# git remote add origin <your-repository-url>",
        "# git push -u origin main"
    ]

    return commands


# Example usage:
if __name__ == "__main__":
    # Example of creating a project structure
    created_dirs = SKILL_project_setup_create_structure("my_fastapi_project")
    print("Created directories:")
    for dir_path in created_dirs:
        print(f"  - {dir_path}")

    # Example of generating config files
    config_results = SKILL_project_setup_generate_config_files("my_fastapi_project")
    print("\nGenerated config files:")
    for filename, status in config_results.items():
        print(f"  - {filename}: {status}")

    # Example of virtual environment commands
    venv_commands = SKILL_project_setup_create_virtual_env("my_fastapi_project")
    print("\nVirtual environment commands (Windows):")
    for cmd in venv_commands['windows']:
        print(f"  {cmd}")

    print("\nVirtual environment commands (Mac/Linux):")
    for cmd in venv_commands['macos_linux']:
        print(f"  {cmd}")