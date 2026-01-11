# Claude Code Skills - Task Management API Project

This directory contains 5 reusable agent skills created for the Task Management API project, as required by the assignment.

## Technical Skills (3)

### 1. FastAPI Endpoint Generator (`fastapi_endpoint_generator.py`)
- **Purpose**: Helps generate FastAPI endpoint code based on user requirements
- **Function**: `SKILL_fastapi_endpoint_generator(endpoint_type, path, request_model, response_model)`
- **Usage**: Generates CRUD endpoint templates for FastAPI applications

### 2. SQLModel Generator (`sqlmodel_generator.py`)
- **Purpose**: Generates SQLModel model classes based on user requirements
- **Functions**:
  - `SKILL_sqlmodel_generator(class_name, fields)` - Creates base model
  - `SKILL_sqlmodel_create_crud_models(base_model_name)` - Creates CRUD variants
- **Usage**: Generates database models with proper typing and validation

### 3. Pytest Generator (`pytest_generator.py`)
- **Purpose**: Generates pytest test cases for FastAPI applications
- **Functions**:
  - `SKILL_pytest_generator(endpoint_type, path, model_name, test_scenario)` - Creates individual tests
  - `SKILL_pytest_generate_complete_suite(endpoints_config)` - Creates complete test suites
- **Usage**: Generates comprehensive test coverage for API endpoints

## Daily Workflow Skills (2)

### 4. Code Review Automation (`code_review_automation.py`)
- **Purpose**: Automates code review by checking for common issues and best practices
- **Functions**:
  - `SKILL_code_review_analyze_python(code_content, file_path)` - Analyzes Python code
  - `SKILL_code_review_generate_report(issues_dict)` - Creates formatted reports
  - `SKILL_code_review_suggest_improvements(code_snippet)` - Suggests improvements
- **Usage**: Performs static analysis and suggests improvements for code quality

### 5. Project Setup Automation (`project_setup_automation.py`)
- **Purpose**: Automates common project setup tasks
- **Functions**:
  - `SKILL_project_setup_create_structure(project_name, structure_config)` - Creates directory structure
  - `SKILL_project_setup_generate_config_files(project_path, config_types)` - Generates config files
  - `SKILL_project_setup_create_virtual_env(project_path, env_name)` - Virtual environment setup
  - `SKILL_project_setup_initialize_git_repo(project_path, initial_commit_msg)` - Git initialization
- **Usage**: Quickly sets up new projects with standard structure and configurations

## How to Use

Each skill is designed to be imported and used independently. The functions follow the naming convention `SKILL_*` to clearly identify them as Claude Code agent skills.