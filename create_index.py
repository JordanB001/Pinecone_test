from pinecone import CloudProvider, IndexEmbed, EmbedModel, Metric, AwsRegion
from pinecone_client import pinecone_client


def pinecone_create_index(index_name: str, cloud: str | CloudProvider, region: str | AwsRegion, model: str | EmbedModel, metric: Metric, field_map: dict) -> tuple[bool, str]:
    if not isinstance(index_name, str):
        raise TypeError("index_name must be a string")

    if not isinstance(cloud, (str, CloudProvider)):
        raise TypeError("cloud must be a string or a CloudProvider object")

    if not isinstance(region, (str, AwsRegion)):
        raise TypeError("region must be a string or an AwsRegion object")

    if not isinstance(model, (str, EmbedModel)):
        raise TypeError("model must be a string or an EmbedModel object")
    
    if not isinstance(metric, Metric):
        raise TypeError("metric must be a Metric object")
    
    if not isinstance(field_map, dict):
        raise TypeError("field_map must be a dictionary")
    
    index_name: str = index_name.lower()
    
    try:
        if pinecone_client.has_index(index_name):
            return False, "An index with the same name already exists"

        pinecone_client.create_index_for_model(
            name=index_name,
            cloud=cloud,
            region=region,
            embed=IndexEmbed(
                model=model,
                metric=metric,
                field_map=field_map
            )
        )

    except Exception as e:
        raise Exception(f"An error occurred while creating the index: {e}")
    
    return True, "Index was created successfully"
    