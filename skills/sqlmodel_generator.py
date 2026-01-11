"""
SQLModel Model Generator Skill for Claude Code
Technical Skill #2

This skill helps Claude generate SQLModel model classes based on user requirements.
"""

def SKILL_sqlmodel_generator(class_name, fields):
    """
    Generates a SQLModel class based on the specified fields.

    Args:
        class_name (str): Name of the model class
        fields (dict): Dictionary of field names and types {'field_name': {'type': 'str', 'optional': True, 'default': None}}

    Returns:
        str: Generated SQLModel class code
    """

    imports = [
        "from sqlmodel import SQLModel, Field",
        "from typing import Optional",
        "from datetime import datetime"
    ]

    class_def = f"class {class_name}(SQLModel, table=True):\n"

    # Add id field by default
    class_def += "    id: Optional[int] = Field(default=None, primary_key=True)\n"

    for field_name, field_props in fields.items():
        field_type = field_props['type']
        optional = field_props.get('optional', False)
        default_value = field_props.get('default', None)

        # Format the field type
        if optional:
            field_def = f"    {field_name}: Optional[{field_type}]"
        else:
            field_def = f"    {field_name}: {field_type}"

        # Add default value
        if default_value is not None:
            if isinstance(default_value, str):
                field_def += f" = \"{default_value}\""
            else:
                field_def += f" = {default_value}"
        elif optional:
            field_def += " = None"
        else:
            field_def += ""  # No default for required fields

        class_def += field_def + "\n"

    # Add timestamps
    class_def += "    created_at: datetime = Field(default_factory=datetime.now)\n"
    class_def += "    updated_at: datetime = Field(default_factory=datetime.now)\n"

    full_code = "\n".join(imports) + "\n\n" + class_def
    return full_code

def SKILL_sqlmodel_create_crud_models(base_model_name):
    """
    Creates Create, Read, and Update models for a base SQLModel.

    Args:
        base_model_name (str): Name of the base model

    Returns:
        str: Generated CRUD model classes
    """
    crud_models = f"""
class {base_model_name}Create(SQLModel):
    # Add required fields here (without id, timestamps)
    pass

class {base_model_name}Read(SQLModel):
    id: int
    # Add all fields from base model
    created_at: datetime
    updated_at: datetime

class {base_model_name}Update(SQLModel):
    # Add fields that can be updated (all optional)
    pass
"""
    return crud_models.strip()

# Example usage:
if __name__ == "__main__":
    fields = {
        "title": {"type": "str", "optional": False},
        "description": {"type": "str", "optional": True, "default": None},
        "completed": {"type": "bool", "optional": False, "default": False}
    }

    model_code = SKILL_sqlmodel_generator("Task", fields)
    print(model_code)

    crud_models = SKILL_sqlmodel_create_crud_models("Task")
    print("\n" + crud_models)