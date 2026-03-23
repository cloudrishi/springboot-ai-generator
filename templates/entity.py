def get_prompt(entity_name: str) -> str:
    return f"""Write a complete Spring Boot JPA entity class for {entity_name}.
Only return the Java code, no explanations.
Class name should be {entity_name}.
Package: com.cloudrishi.springbootaigenerator.entity
"""