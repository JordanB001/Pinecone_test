from pinecone.db_data.index import Index
from pinecone.core.openapi.db_data.model.index_description import IndexDescription
from pinecone_client import pinecone_client


def upsert_records(index_name: str, namespace: str, records: list[dict]) -> tuple[bool, str]:
    if not isinstance(index_name, str):
        raise TypeError("index_name must be a string")
    
    if not isinstance(namespace, str):
        raise TypeError("namespace must be a string")
    
    if not isinstance(records, list) or not all(isinstance(record, dict) for record in records):
        raise TypeError("records must be a list of dictionaries")

    
    index_name: str = index_name.lower()
    
    try:
        if not pinecone_client.has_index(index_name):
            return False, f"The index '{index_name}' does not exist"
        
        target_index: Index = pinecone_client.Index(index_name)
        target_index.upsert_records(namespace=namespace, records=records)
    except Exception as e:
        raise Exception("An error occurred while upserting records into the namespace")
    
    return True, "Records were upserted successfully"


def view_stats(index_name) -> IndexDescription:
    if not isinstance(index_name, str):
        raise TypeError("index_name must be a string")
    index_name: str = index_name.lower()
    try:
        target_index: Index = pinecone_client.Index(index_name)
        return target_index.describe_index_stats()
    except Exception as e:
        raise Exception("An error occurred while retrieving index statistics")