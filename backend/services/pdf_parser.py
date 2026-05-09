import fitz  # PyMuPDF
from PIL import Image
import io
import base64
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)


class PDFParser:
    def __init__(self):
        self.chunk_size = 500  # characters per chunk
        self.chunk_overlap = 50
    
    def parse_pdf(self, pdf_path: str) -> Dict[str, Any]:
        """
        Parse PDF and extract text, images, tables, and charts
        """
        doc = fitz.open(pdf_path)
        
        chunks = []
        images = []
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            
            # Extract text
            text = page.get_text()
            if text.strip():
                page_chunks = self._create_chunks(text, page_num)
                chunks.extend(page_chunks)
            
            # Extract images
            page_images = self._extract_images(page, page_num)
            images.extend(page_images)
        
        doc.close()
        
        logger.info(f"Extracted {len(chunks)} text chunks and {len(images)} images")
        
        return {
            'chunks': chunks,
            'images': images
        }
    
    def _create_chunks(self, text: str, page_num: int) -> List[Dict[str, Any]]:
        """
        Split text into chunks with overlap
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            
            if chunk_text.strip():
                chunks.append({
                    'content': chunk_text,
                    'page': page_num + 1,
                    'type': 'text'
                })
            
            start += self.chunk_size - self.chunk_overlap
        
        return chunks
    
    def _extract_images(self, page, page_num: int) -> List[Dict[str, Any]]:
        """
        Extract images from a PDF page
        """
        images = []
        image_list = page.get_images(full=True)
        
        for img_index, img in enumerate(image_list):
            try:
                xref = img[0]
                base_image = page.parent.extract_image(xref)
                image_bytes = base_image["image"]
                
                # Convert to PIL Image
                image = Image.open(io.BytesIO(image_bytes))
                
                # Convert to RGB if necessary
                if image.mode != 'RGB':
                    image = image.convert('RGB')
                
                # Resize if too large
                max_size = (800, 800)
                image.thumbnail(max_size, Image.Resampling.LANCZOS)
                
                # Convert to base64
                buffered = io.BytesIO()
                image.save(buffered, format="JPEG", quality=85)
                img_base64 = base64.b64encode(buffered.getvalue()).decode()
                
                # Create description for the image
                description = self._generate_image_description(page, page_num, img_index)
                
                images.append({
                    'image_base64': img_base64,
                    'page': page_num + 1,
                    'type': 'image',
                    'description': description
                })
                
            except Exception as e:
                logger.warning(f"Could not extract image {img_index} from page {page_num}: {str(e)}")
                continue
        
        return images
    
    def _generate_image_description(self, page, page_num: int, img_index: int) -> str:
        """
        Generate a description for the image based on surrounding text
        """
        # Get text from the page
        text = page.get_text()
        
        # Simple description - in production, you might use OCR or ML for better descriptions
        description = f"Image {img_index + 1} from page {page_num + 1}"
        
        # Try to find nearby text that might describe the image
        lines = text.split('\n')
        for line in lines:
            if any(keyword in line.lower() for keyword in ['figure', 'chart', 'table', 'graph', 'diagram']):
                description += f": {line.strip()}"
                break
        
        return description
