from pinecone import Pinecone
from dotenv import load_dotenv
from os import getenv


load_dotenv()
PINECONE_API_KEY: str = getenv("PINECONE_API_KEY")

pinecone_client: Pinecone = Pinecone(api_key=PINECONE_API_KEY)
