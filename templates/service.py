def get_prompt(entity_name: str) -> str:
    return f"""Write a complete Spring Boot service class for {entity_name} with full CRUD operations.
Use {entity_name}Repository for database operations.
Include getAll, getById, create, update and delete methods.
Only return the Java code, no explanations.
Class name should be {entity_name}Service.
Package: com.cloudrishi.springbootaigenerator.service
"""