from pinecone.db_data.index import Index
from pinecone.core.openapi.db_data.model.search_records_response import SearchRecordsResponse
from pinecone_client import pinecone_client


def sementic_search(query: str, index_name: str, namespace: str, limit: int=10) -> SearchRecordsResponse:
    if not isinstance(query, str):
        raise TypeError("query must be a string")
    
    if not isinstance(index_name, str):
        raise TypeError("index_name must be a string")
    
    if not isinstance(namespace, str):
        raise TypeError("namespace must be a string")
    
    if not isinstance(limit, int):
        raise TypeError("limit must be an integer")
    if limit < 1:
        raise ValueError("limit must be at least 1")
    
    
    index_name: str = index_name.lower()
    
    try:
        target_index: Index = pinecone_client.Index(index_name)
        results = target_index.search(
            namespace=namespace,
            query={
                "top_k": limit,
                "inputs": {
                    "text": query
                }
            }
        )
    except Exception as e:
        raise Exception("An error occurred during the semantic search")
    
    return results