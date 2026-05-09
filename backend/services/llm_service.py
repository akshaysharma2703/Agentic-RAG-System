from groq import Groq
import os
from typing import List
import logging

logger = logging.getLogger(__name__)


class LLMService:
    def __init__(self):
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.client = Groq(api_key=api_key)
        self.model = 'llama-3.1-8b-instant'
        self.temperature = 0.3
        self.max_tokens = 1000
        logger.info("Groq LLM Service initialized")
    
    def generate_summary(self, query: str, context: str, num_images: int = 0) -> str:
        """
        Generate a summary using Groq LLM
        """
        try:
            # Create system prompt
            system_prompt = """You are an expert research assistant helping users understand documents. 
Your task is to provide accurate, comprehensive summaries based on the provided context.
If images, tables, or charts are mentioned, acknowledge them in your response.
Be concise but thorough, and cite specific information from the context."""
            
            # Create user prompt
            image_info = f"\n\nNote: {num_images} relevant image(s)/chart(s)/table(s) are included with this response." if num_images > 0 else ""
            
            user_prompt = f"""Based on the following context, answer this query: {query}

Context:
{context}
{image_info}

Provide a clear, well-structured summary that directly addresses the query. If the context contains information about charts, tables, or figures, mention them in your response."""
            
            # Generate response
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                model=self.model,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            summary = chat_completion.choices[0].message.content
            logger.info("Generated summary successfully")
            
            return summary
        
        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            raise
