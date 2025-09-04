from pinecone import CloudProvider, EmbedModel, Metric, AwsRegion
from pinecone.core.openapi.db_data.model.index_description import IndexDescription
from pinecone.core.openapi.db_data.model.search_records_response import SearchRecordsResponse
from create_index import pinecone_create_index
from upsert_records import upsert_records, view_stats
from records import records
from time import sleep
from sementic_search import sementic_search


### CONFIG ###
INDEX_NAME: str = "myfirstindex"
CLOUD: CloudProvider = CloudProvider.AWS
REGION: AwsRegion = AwsRegion.US_EAST_1
MODEL: EmbedModel = EmbedModel.Multilingual_E5_Large
METRIC: Metric = Metric.COSINE
FIELD_MAP: dict = {"text": "description"}

NAMESPACE: str = "example-namespace"
##############

if __name__ == "__main__":
    success, msg = pinecone_create_index(
        index_name=INDEX_NAME,
        cloud=CLOUD,
        region=REGION,
        model=MODEL,
        metric=METRIC,
        field_map=FIELD_MAP
    )
    if not success:
        print(msg)

    success, msg = upsert_records(index_name=INDEX_NAME, namespace=NAMESPACE, records=records)
    if not success:
        print(msg)
    sleep(5)
    
    stats: IndexDescription = view_stats(index_name=INDEX_NAME)
    print(stats)
    
    while True:
        print("-------------------")
        query: str = input("Enter your query (Ctrl + C to exit): ")
        results: SearchRecordsResponse = sementic_search(query=query, index_name=INDEX_NAME, namespace=NAMESPACE, limit=5)
        
        for hit in results['result']['hits']:
            print(f"id: {hit["_id"]}, score: {hit["_score"]}, description: {hit["fields"]["description"]}")
    
    
    