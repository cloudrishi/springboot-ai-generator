def get_prompt(entity_name: str) -> str:
    return f"""Write a complete Spring Boot JPA repository interface for {entity_name}.
Only return the Java code, no explanations.
Interface name should be {entity_name}Repository.
Package: com.cloudrishi.springbootaigenerator.repository
"""