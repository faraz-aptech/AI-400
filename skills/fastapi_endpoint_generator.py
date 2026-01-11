"""
FastAPI Endpoint Generator Skill for Claude Code
Technical Skill #1

This skill helps Claude generate FastAPI endpoint code based on user requirements.
"""

def SKILL_fastapi_endpoint_generator(endpoint_type, path, request_model=None, response_model=None):
    """
    Generates a FastAPI endpoint based on the specified parameters.

    Args:
        endpoint_type (str): Type of endpoint ('GET', 'POST', 'PUT', 'DELETE')
        path (str): URL path for the endpoint
        request_model (str): Name of the request model (for POST/PUT)
        response_model (str): Name of the response model

    Returns:
        str: Generated FastAPI endpoint code
    """

    endpoint_type = endpoint_type.upper()

    if endpoint_type == 'GET':
        if '{id}' in path or '<id>' in path:
            code = f'''@router.get("{path}", response_model={response_model or "dict"})
def read_item(item_id: int = Path(...), session: Session = Depends(get_session)):
    # Retrieve item by ID
    item = session.get(Model, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item'''
        else:
            code = f'''@router.get("{path}", response_model=list[{response_model or "dict"}])
def read_items(session: Session = Depends(get_session)):
    # Retrieve all items
    items = session.exec(select(Model)).all()
    return items'''

    elif endpoint_type == 'POST':
        code = f'''@router.post("{path}", response_model={response_model or "dict"}, status_code=201)
def create_item(item: {request_model or "ModelCreate"}, session: Session = Depends(get_session)):
    # Create a new item
    db_item = Model.model_validate(item)
    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item'''

    elif endpoint_type == 'PUT':
        code = f'''@router.put("{path}", response_model={response_model or "dict"})
def update_item(item_id: int = Path(...), item_update: {request_model or "ModelUpdate"} = Body(...), session: Session = Depends(get_session)):
    # Update an existing item
    db_item = session.get(Model, item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    item_data = item_update.model_dump(exclude_unset=True)
    for key, value in item_data.items():
        setattr(db_item, key, value)

    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item'''

    elif endpoint_type == 'DELETE':
        code = f'''@router.delete("{path}")
def delete_item(item_id: int = Path(...), session: Session = Depends(get_session)):
    # Delete an item
    item = session.get(Model, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    session.delete(item)
    session.commit()
    return {{"message": "Item deleted successfully"}}'''

    else:
        raise ValueError("Endpoint type must be GET, POST, PUT, or DELETE")

    return code.strip()

# Example usage:
if __name__ == "__main__":
    endpoint_code = SKILL_fastapi_endpoint_generator('POST', '/users', 'UserCreate', 'User')
    print(endpoint_code)