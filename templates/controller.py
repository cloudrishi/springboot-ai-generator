def get_prompt(entity_name: str) -> str:
    return f"""Write a complete Spring Boot REST controller for a {entity_name} API with full CRUD operations.
Only return the Java code, no explanations.
Class name should be {entity_name}Controller.
Package: com.cloudrishi.springbootaigenerator.controller
"""