from pinecone import Pinecone, ServerlessSpec
import os
from typing import List, Dict, Any
import logging
import time

logger = logging.getLogger(__name__)


class VectorStore:
    def __init__(self, embedding_service):
        self.embedding_service = embedding_service
        
        api_key = os.getenv('PINECONE_API_KEY')
        if not api_key:
            raise ValueError("PINECONE_API_KEY not found in environment variables")
        
        self.index_name = os.getenv('PINECONE_INDEX_NAME', 'pdf-rag-index')
        
        # Initialize Pinecone
        self.pc = Pinecone(api_key=api_key)
        
        # Create index if it doesn't exist
        self._create_index_if_not_exists()
        
        # Connect to index
        self.index = self.pc.Index(self.index_name)
        logger.info(f"Connected to Pinecone index: {self.index_name}")
    
    def _create_index_if_not_exists(self):
        """
        Create Pinecone index if it doesn't exist
        """
        try:
            # List indexes - returns list of index info objects
            existing_indexes = self.pc.list_indexes()
            index_names = [index['name'] for index in existing_indexes]
            
            if self.index_name not in index_names:
                logger.info(f"Creating new index: {self.index_name}")
                self.pc.create_index(
                    name=self.index_name,
                    dimension=768,  # Gemini embedding dimension
                    metric='cosine',
                    spec=ServerlessSpec(
                        cloud='aws',
                        region='us-east-1'
                    )
                )
                # Wait for index to be ready
                time.sleep(10)
                logger.info(f"Index {self.index_name} created successfully")
            else:
                logger.info(f"Index {self.index_name} already exists")
        except Exception as e:
            logger.error(f"Error creating index: {str(e)}")
            raise
    
    def add_documents(self, chunks: List[Dict[str, Any]], images: List[Dict[str, Any]], metadata: Dict[str, Any]):
        """
        Add documents and images to vector store
        """
        vectors = []
        
        # Process text chunks
        for idx, chunk in enumerate(chunks):
            try:
                embedding = self.embedding_service.embed_text(chunk['content'])
                
                vector_id = f"text_{metadata['filename']}_{idx}"
                vector_metadata = {
                    'type': 'text',
                    'content': chunk['content'],
                    'page': chunk['page'],
                    'filename': metadata['filename']
                }
                
                vectors.append({
                    'id': vector_id,
                    'values': embedding,
                    'metadata': vector_metadata
                })
            except Exception as e:
                logger.warning(f"Error processing chunk {idx}: {str(e)}")
                continue
        
        # Process images
        for idx, image in enumerate(images):
            try:
                # Use image description for embedding
                embedding = self.embedding_service.embed_text(image['description'])
                
                vector_id = f"image_{metadata['filename']}_{idx}"
                vector_metadata = {
                    'type': 'image',
                    'description': image['description'],
                    'image_base64': image['image_base64'],
                    'page': image['page'],
                    'filename': metadata['filename']
                }
                
                vectors.append({
                    'id': vector_id,
                    'values': embedding,
                    'metadata': vector_metadata
                })
            except Exception as e:
                logger.warning(f"Error processing image {idx}: {str(e)}")
                continue
        
        # Upsert vectors in batches
        batch_size = 100
        for i in range(0, len(vectors), batch_size):
            batch = vectors[i:i + batch_size]
            self.index.upsert(vectors=batch)
        
        logger.info(f"Added {len(vectors)} vectors to index")
    
    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for relevant documents and images
        """
        try:
            # Generate query embedding
            query_embedding = self.embedding_service.embed_query(query)
            
            # Search in Pinecone
            results = self.index.query(
                vector=query_embedding,
                top_k=top_k,
                include_metadata=True
            )
            
            # Format results
            formatted_results = []
            for match in results['matches']:
                result = {
                    'id': match['id'],
                    'score': match['score'],
                    'type': match['metadata']['type']
                }
                
                if match['metadata']['type'] == 'text':
                    result['content'] = match['metadata']['content']
                elif match['metadata']['type'] == 'image':
                    result['description'] = match['metadata']['description']
                    result['image_base64'] = match['metadata']['image_base64']
                
                formatted_results.append(result)
            
            logger.info(f"Found {len(formatted_results)} relevant results")
            return formatted_results
        
        except Exception as e:
            logger.error(f"Error searching vector store: {str(e)}")
            raise
    
    def reset(self):
        """
        Delete all vectors from the index
        """
        try:
            self.index.delete(delete_all=True)
            logger.info("Vector store reset successfully")
        except Exception as e:
            logger.error(f"Error resetting vector store: {str(e)}")
            raise
