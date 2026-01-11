"""
Code Review Automation Skill for Claude Code
Daily Workflow Skill #1

This skill helps automate code review by checking for common issues, best practices, and potential improvements.
"""

import ast
import re


def SKILL_code_review_analyze_python(code_content, file_path="unknown"):
    """
    Performs static analysis on Python code to identify potential issues.

    Args:
        code_content (str): Content of the Python file to analyze
        file_path (str): Path of the file (for reference in issues)

    Returns:
        dict: Analysis results with categorized issues
    """
    issues = {
        'critical': [],
        'high': [],
        'medium': [],
        'low': [],
        'style': [],
        'security': []
    }

    try:
        tree = ast.parse(code_content)
    except SyntaxError as e:
        issues['critical'].append(f"Syntax error in {file_path}: {e}")
        return issues

    # Check for import issues and best practices
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            # Check for wildcard imports
            for alias in node.names:
                if alias.name == "*":
                    issues['style'].append(f"Wildcard import detected in {file_path} at line {node.lineno}. Use specific imports instead.")

        elif isinstance(node, ast.Import):
            # Check for deprecated or problematic imports
            for alias in node.names:
                if alias.name == 'cgi' or (node.module and 'cgi' in node.module):
                    issues['security'].append(f"Potentially insecure import 'cgi' detected in {file_path} at line {node.lineno}")

    # Check for common issues in the text content
    lines = code_content.split('\n')
    for i, line in enumerate(lines, 1):
        # Check for lines that are too long
        if len(line) > 88:
            issues['style'].append(f"Line {i} in {file_path} is too long ({len(line)} > 88 characters)")

        # Check for print statements (debugging code)
        if re.search(r'\bprint\s*\(', line):
            issues['medium'].append(f"Debug print statement found in {file_path} at line {i}")

        # Check for potential security issues
        if re.search(r'\beval\s*\(|exec\s*\(|__import__\s*\(', line):
            issues['security'].append(f"Potentially dangerous function detected in {file_path} at line {i}")

        # Check for hardcoded passwords/keys
        if re.search(r'password|secret|key|token', line, re.IGNORECASE) and ('=' in line or ':"' in line or ":'" in line):
            if '***' not in line and '...' not in line and 'placeholder' not in line.lower():
                issues['security'].append(f"Potential hardcoded credential found in {file_path} at line {i}")

        # Check for SQL injection risks
        if re.search(r'\bf"?[\'"]\s*\+\s*.*\s*\+\s*[\'"]f"?|\bformat\s*\(|f"', line) and re.search(r'sql|query|SELECT|INSERT|UPDATE|DELETE', line, re.IGNORECASE):
            issues['security'].append(f"Potential SQL injection risk in {file_path} at line {i}")

    return issues


def SKILL_code_review_generate_report(issues_dict):
    """
    Generates a formatted code review report from the analysis results.

    Args:
        issues_dict (dict): Issues dictionary from SKILL_code_review_analyze_python

    Returns:
        str: Formatted review report
    """
    report = "Code Review Report\n"
    report += "=" * 50 + "\n\n"

    total_issues = sum(len(v) for v in issues_dict.values())
    report += f"Total Issues Found: {total_issues}\n\n"

    # Define priority order
    priority_order = ['security', 'critical', 'high', 'medium', 'low', 'style']

    for category in priority_order:
        if issues_dict[category]:
            report += f"{category.upper()} ISSUES:\n"
            report += "-" * 30 + "\n"
            for issue in issues_dict[category]:
                report += f"  • {issue}\n"
            report += "\n"

    if total_issues == 0:
        report += "No issues found. Code looks good!\n"

    return report


def SKILL_code_review_suggest_improvements(code_snippet):
    """
    Suggests specific improvements for a given code snippet.

    Args:
        code_snippet (str): Code snippet to analyze

    Returns:
        list: List of improvement suggestions with explanations
    """
    suggestions = []

    # Check for missing docstrings
    if ('def ' in code_snippet or 'class ' in code_snippet) and '"""' not in code_snippet and "'''" not in code_snippet:
        suggestions.append({
            "type": "documentation",
            "suggestion": "Add docstrings to functions and classes",
            "reason": "Good documentation improves code maintainability"
        })

    # Check for missing type hints
    if re.search(r'def \w+\([^)]*\):', code_snippet) and '->' not in code_snippet:
        suggestions.append({
            "type": "typing",
            "suggestion": "Add return type hints to functions",
            "reason": "Type hints improve code clarity and help with IDE support"
        })

    # Check for exception handling
    if 'try:' in code_snippet and 'except:' in code_snippet:
        if 'Exception as' not in code_snippet:
            suggestions.append({
                "type": "error_handling",
                "suggestion": "Use specific exception types instead of bare 'except:'",
                "reason": "Bare except clauses can hide unexpected errors"
            })

    # Check for database connection handling
    if 'session' in code_snippet and ('commit' in code_snippet or 'close' in code_snippet):
        if 'try:' not in code_snippet or 'finally:' not in code_snippet:
            suggestions.append({
                "type": "resource_management",
                "suggestion": "Use try/finally or context managers for database sessions",
                "reason": "Ensures proper cleanup of database connections"
            })

    return suggestions


# Example usage:
if __name__ == "__main__":
    sample_code = '''
def get_user_data(user_id):
    # This function gets user data
    import cgi  # Security issue
    print("Debug: Getting user data")  # Style issue
    sql_query = "SELECT * FROM users WHERE id = " + str(user_id)  # Security issue
    return eval(sql_query)  # Security issue
'''

    issues = SKILL_code_review_analyze_python(sample_code, "example.py")
    report = SKILL_code_review_generate_report(issues)
    print(report)

    suggestions = SKILL_code_review_suggest_improvements(sample_code)
    print("Suggestions:")
    for suggestion in suggestions:
        print(f"  - {suggestion['suggestion']} ({suggestion['type']}): {suggestion['reason']}")