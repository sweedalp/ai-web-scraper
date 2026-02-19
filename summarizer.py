"""
Azure OpenAI Summarizer Module
Handles summarization using structured prompts with LLM.
Tests: Ensuring summaries are accurate, concise, and factually grounded.
"""

import os
from openai import AzureOpenAI
from typing import Dict, Optional
import logging
import json

logger = logging.getLogger(__name__)


class SummarizerError(Exception):
    """Base exception for summarizer errors"""
    pass


class AzureOpenAISummarizer:
    """
    Generates high-quality summaries using Azure OpenAI with structured prompts.
    Ensures summaries are accurate, concise, and factually grounded.
    """
    
    def __init__(self, api_key: str, endpoint: str, deployment_name: str):
        """
        Initialize Azure OpenAI summarizer.
        
        Args:
            api_key: Azure OpenAI API key
            endpoint: Azure OpenAI endpoint URL
            deployment_name: Deployment name (model)
        """
        try:
            self.client = AzureOpenAI(
                api_key=api_key,
                api_version="2024-02-15-preview",
                azure_endpoint=endpoint
            )
            self.deployment_name = deployment_name
            logger.info("Azure OpenAI client initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Azure OpenAI client: {str(e)}")
            raise SummarizerError(f"Initialization failed: {str(e)}")
    
    def create_summary_prompt(self, content: str, title: str = None, 
                            style: str = "concise") -> str:
        """
        Create a structured prompt for summarization.
        
        Args:
            content: Content to summarize
            title: Optional title of the content
            style: Summary style ('concise', 'detailed', 'bullet')
            
        Returns:
            Structured prompt
        """
        title_context = f"Title: {title}\n\n" if title else ""
        
        if style == "concise":
            instruction = """Create a concise summary (3-5 sentences) that captures the main points and key insights. 
Focus on the most important information and maintain factual accuracy."""
        elif style == "detailed":
            instruction = """Create a detailed summary (2-3 paragraphs) that covers:
1. Main topic and context
2. Key points and arguments
3. Important details and conclusions
Maintain factual accuracy and include relevant supporting information."""
        elif style == "bullet":
            instruction = """Create a bullet-point summary that includes:
• Main topic (1 sentence)
• Key points (3-5 bullet points)
• Conclusion or implications (1 sentence)
Maintain factual accuracy and clarity."""
        else:
            instruction = "Create a clear and accurate summary of the content."
        
        prompt = f"""You are an expert summarization assistant for an enterprise research system. 
Your task is to create accurate, concise, and factually grounded summaries.

{title_context}Content to summarize:
{content}

{instruction}

Important guidelines:
- Stay factually accurate to the source content
- Do not add information not present in the source
- Use clear, professional language
- Focus on signal, not noise
- If the content is unclear or lacks substance, state this briefly

Summary:"""
        
        return prompt
    
    def summarize(self, content: str, title: str = None, 
                 style: str = "concise", max_tokens: int = 500,
                 temperature: float = 0.3) -> Dict:
        """
        Generate a summary of the content using Azure OpenAI.
        
        Args:
            content: Content to summarize
            title: Optional title
            style: Summary style
            max_tokens: Maximum tokens for summary
            temperature: Sampling temperature (0.0-1.0, lower = more focused)
            
        Returns:
            Dictionary with summary and metadata
        """
        try:
            # Create the prompt
            prompt = self.create_summary_prompt(content, title, style)
            
            logger.info(f"Generating {style} summary...")
            
            # Call Azure OpenAI
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=[
                    {"role": "system", "content": "You are an expert summarization assistant that creates accurate, concise, and factually grounded summaries."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=temperature,
                top_p=0.95,
                frequency_penalty=0.0,
                presence_penalty=0.0
            )
            
            # Extract summary
            summary = response.choices[0].message.content.strip()
            
            logger.info(f"Summary generated successfully ({len(summary)} characters)")
            
            return {
                'success': True,
                'summary': summary,
                'style': style,
                'tokens_used': response.usage.total_tokens,
                'prompt_tokens': response.usage.prompt_tokens,
                'completion_tokens': response.usage.completion_tokens,
                'model': self.deployment_name
            }
            
        except Exception as e:
            logger.error(f"Summarization error: {str(e)}")
            return {
                'success': False,
                'error': f'Summarization failed: {str(e)}'
            }
    
    def extract_key_insights(self, content: str, title: str = None) -> Dict:
        """
        Extract key insights and main themes from content.
        
        Args:
            content: Content to analyze
            title: Optional title
            
        Returns:
            Dictionary with key insights
        """
        try:
            title_context = f"Title: {title}\n\n" if title else ""
            
            prompt = f"""Analyze the following content and extract:
1. Main topic or theme (1 sentence)
2. Three to five key insights or takeaways (bullet points)
3. One sentence conclusion

{title_context}Content:
{content}

Provide the analysis in a structured format."""
            
            logger.info("Extracting key insights...")
            
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=[
                    {"role": "system", "content": "You are an expert content analyst."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=400,
                temperature=0.3,
                top_p=0.95
            )
            
            insights = response.choices[0].message.content.strip()
            
            logger.info("Key insights extracted successfully")
            
            return {
                'success': True,
                'insights': insights,
                'tokens_used': response.usage.total_tokens
            }
            
        except Exception as e:
            logger.error(f"Insight extraction error: {str(e)}")
            return {
                'success': False,
                'error': f'Insight extraction failed: {str(e)}'
            }
    
    def generate_structured_summary(self, content: str, title: str = None) -> Dict:
        """
        Generate a structured summary with multiple perspectives.
        
        Args:
            content: Content to summarize
            title: Optional title
            
        Returns:
            Dictionary with structured summary components
        """
        try:
            results = {}
            
            # Generate concise summary
            concise = self.summarize(content, title, style="concise", max_tokens=200)
            if concise['success']:
                results['concise_summary'] = concise['summary']
                results['tokens_used'] = concise['tokens_used']
            
            # Generate bullet point summary
            bullet = self.summarize(content, title, style="bullet", max_tokens=300)
            if bullet['success']:
                results['bullet_summary'] = bullet['summary']
                results['tokens_used'] = results.get('tokens_used', 0) + bullet['tokens_used']
            
            # Extract key insights
            insights = self.extract_key_insights(content, title)
            if insights['success']:
                results['key_insights'] = insights['insights']
                results['tokens_used'] = results.get('tokens_used', 0) + insights['tokens_used']
            
            if results:
                results['success'] = True
                logger.info("Structured summary generated successfully")
            else:
                results = {
                    'success': False,
                    'error': 'Failed to generate any summary components'
                }
            
            return results
            
        except Exception as e:
            logger.error(f"Structured summary error: {str(e)}")
            return {
                'success': False,
                'error': f'Structured summary failed: {str(e)}'
            }


def create_summarizer_from_env() -> AzureOpenAISummarizer:
    """
    Create a summarizer instance from environment variables.
    
    Returns:
        Configured AzureOpenAISummarizer instance
        
    Raises:
        SummarizerError: If required environment variables are missing
    """
    api_key = os.getenv('AZURE_OPENAI_API_KEY')
    endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')
    deployment = os.getenv('AZURE_DEPLOYMENT_NAME')
    
    if not all([api_key, endpoint, deployment]):
        missing = []
        if not api_key:
            missing.append('AZURE_OPENAI_API_KEY')
        if not endpoint:
            missing.append('AZURE_OPENAI_ENDPOINT')
        if not deployment:
            missing.append('AZURE_DEPLOYMENT_NAME')
        
        raise SummarizerError(f"Missing environment variables: {', '.join(missing)}")
    
    return AzureOpenAISummarizer(api_key, endpoint, deployment)
