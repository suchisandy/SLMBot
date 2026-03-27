from __future__ import annotations

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class Phi3MiniService:
    def __init__(self):
        self.model_name = "microsoft/Phi-3-mini-4k-instruct"
        self.tokenizer = None
        self.model = None
        self.generator = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
    def load_model(self):
        """Load Phi-3 Mini model with optimizations"""
        try:
            logger.info(f"Loading Phi-3 Mini on {self.device}...")
            
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                trust_remote_code=True
            )
            
            # Load model with optimizations
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                device_map="auto" if self.device == "cuda" else None,
                trust_remote_code=True,
                low_cpu_mem_usage=True
            )
            
            # Create generation pipeline
            self.generator = pipeline(
                "text-generation",
                model=self.model,
                tokenizer=self.tokenizer,
                device=0 if self.device == "cuda" else -1,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32
            )
            
            logger.info("Phi-3 Mini loaded successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Failed to load Phi-3 Mini: {e}")
            return False
    
    def generate_answer(self, query: str, context: str = "") -> str:
        """Generate answer using Phi-3 Mini with context"""
        if not self.generator:
            return "Model not loaded. Please try again later."
        
        try:
            # Create prompt with context
            if context:
                prompt = f"""Based on the following context, please answer the question accurately and concisely:

Context:
{context}

Question: {query}

Answer:"""
            else:
                prompt = f"""Please answer this question concisely and accurately:

Question: {query}

Answer:"""
            
            # Generate response
            responses = self.generator(
                prompt,
                max_length=500,
                temperature=0.7,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id,
                num_return_sequences=1
            )
            
            # Extract answer
            full_response = responses[0]["generated_text"]
            
            # Clean up response
            if "Answer:" in full_response:
                answer = full_response.split("Answer:")[-1].strip()
            else:
                answer = full_response.strip()
            
            # Limit answer length
            if len(answer) > 300:
                answer = answer[:300].rsplit(" ", 1)[0] + "..."
            
            return answer
            
        except Exception as e:
            logger.error(f"Generation error: {e}")
            return "I apologize, but I encountered an error generating a response."
    
    def generate_response(self, prompt: str, max_length: int = 200, temperature: float = 0.7, 
                         do_sample: bool = True, top_p: float = 0.9, top_k: int = 50):
        """Generate response using Phi-3 Mini with custom parameters"""
        if not self.generator:
            return "Model not loaded. Please try again later."
        
        try:
            # Generate response with custom parameters
            responses = self.generator(
                prompt,
                max_length=max_length,
                temperature=temperature,
                do_sample=do_sample,
                top_p=top_p,
                top_k=top_k,
                pad_token_id=self.tokenizer.eos_token_id,
                num_return_sequences=1
            )
            
            # Extract answer
            full_response = responses[0]["generated_text"]
            
            # Clean up response
            if "Assistant:" in full_response:
                answer = full_response.split("Assistant:")[-1].strip()
            elif "Answer:" in full_response:
                answer = full_response.split("Answer:")[-1].strip()
            else:
                answer = full_response.strip()
            
            # Limit answer length
            if len(answer) > 300:
                answer = answer[:300].rsplit(" ", 1)[0] + "..."
            
            return answer
            
        except Exception as e:
            logger.error(f"Generation error: {e}")
            return "I apologize, but I encountered an error generating a response."
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate embeddings using Phi-3 Mini (alternative to current system)"""
        try:
            # Tokenize text
            inputs = self.tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                max_length=512
            )
            
            if self.device == "cuda":
                inputs = {k: v.to(self.device) for k, v in inputs.items()}
            
            # Get embeddings from last hidden state
            with torch.no_grad():
                outputs = self.model(**inputs, output_hidden_states=True)
                hidden_states = outputs.hidden_states
                
                # Use last layer's mean pooling
                last_hidden = hidden_states[-1]
                embeddings = last_hidden.mean(dim=1).squeeze()
                
                # Convert to list
                if self.device == "cuda":
                    embeddings = embeddings.cpu()
                
                return embeddings.tolist()
                
        except Exception as e:
            logger.error(f"Embedding error: {e}")
            # Fallback to current system
            from app.services.embeddings import embed_text
            return embed_text(text)

# Global instance
phi3_service = Phi3MiniService()
