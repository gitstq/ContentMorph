#!/usr/bin/env python3
"""
ContentMorph - 轻量级多源内容智能转换引擎
Lightweight Multi-Source Content Intelligent Transformation Engine

Zero dependencies, pure Python implementation for content transformation.
"""

import argparse
import json
import re
import sys
import urllib.request
import urllib.error
import urllib.parse
from pathlib import Path
from typing import Optional, Dict, List, Any
from html.parser import HTMLParser
import subprocess
import os

__version__ = "1.0.0"
__author__ = "gitstq"


class HTMLTextExtractor(HTMLParser):
    """Extract text content from HTML."""

    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.in_script = False
        self.in_style = False
        self.skip_tags = {'script', 'style', 'nav', 'footer', 'header', 'aside'}

    def handle_starttag(self, tag, attrs):
        if tag in self.skip_tags:
            setattr(self, f'in_{tag}', True)
        if tag == 'br':
            self.text_parts.append('\n')
        elif tag in ('p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li'):
            self.text_parts.append('\n')

    def handle_endtag(self, tag):
        if tag in self.skip_tags:
            setattr(self, f'in_{tag}', False)
        if tag in ('p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li'):
            self.text_parts.append('\n')

    def handle_data(self, data):
        if not any(getattr(self, f'in_{tag}', False) for tag in self.skip_tags):
            self.text_parts.append(data)

    def get_text(self) -> str:
        text = ''.join(self.text_parts)
        text = re.sub(r'\n\s*\n', '\n\n', text)
        text = re.sub(r'[ \t]+', ' ', text)
        return text.strip()


class ContentFetcher:
    """Fetch content from various sources."""

    USER_AGENTS = {
        'default': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'googlebot': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
        'bingbot': 'Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)',
    }

    @staticmethod
    def fetch_url(url: str, use_bot_ua: bool = False) -> str:
        """Fetch content from URL with retry logic."""
        user_agent = ContentFetcher.USER_AGENTS['googlebot'] if use_bot_ua else ContentFetcher.USER_AGENTS['default']

        headers = {
            'User-Agent': user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'identity',
            'Connection': 'keep-alive',
        }

        if use_bot_ua:
            headers['X-Forwarded-For'] = '66.249.66.1'

        req = urllib.request.Request(url, headers=headers)

        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                content_type = response.headers.get('Content-Type', '')
                charset = 'utf-8'

                if 'charset=' in content_type:
                    match = re.search(r'charset=([\w-]+)', content_type)
                    if match:
                        charset = match.group(1)

                content = response.read()
                return content.decode(charset, errors='replace')
        except urllib.error.HTTPError as e:
            raise Exception(f"HTTP Error {e.code}: {e.reason}")
        except urllib.error.URLError as e:
            raise Exception(f"URL Error: {e.reason}")
        except Exception as e:
            raise Exception(f"Fetch error: {str(e)}")

    @staticmethod
    def extract_text_from_html(html: str) -> str:
        """Extract clean text from HTML."""
        extractor = HTMLTextExtractor()
        try:
            extractor.feed(html)
            return extractor.get_text()
        except Exception:
            text = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL | re.IGNORECASE)
            text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)
            text = re.sub(r'<[^>]+>', ' ', text)
            text = re.sub(r'\s+', ' ', text)
            return text.strip()

    @staticmethod
    def fetch_with_fallback(url: str) -> str:
        """Try multiple strategies to fetch content."""
        strategies = [
            (False, "Standard request"),
            (True, "Googlebot UA"),
        ]

        last_error = None
        for use_bot, desc in strategies:
            try:
                html = ContentFetcher.fetch_url(url, use_bot_ua=use_bot)
                text = ContentFetcher.extract_text_from_html(html)
                if len(text) > 500:
                    return text
            except Exception as e:
                last_error = e
                continue

        raise Exception(f"Failed to fetch content after all strategies. Last error: {last_error}")


class FileProcessor:
    """Process various file formats."""

    SUPPORTED_EXTENSIONS = {
        '.txt', '.md', '.markdown', '.json', '.py', '.js', '.ts',
        '.html', '.htm', '.css', '.xml', '.yaml', '.yml',
        '.rst', '.csv', '.log'
    }

    @staticmethod
    def read_file(filepath: str) -> str:
        """Read content from file."""
        path = Path(filepath)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")

        if path.suffix.lower() not in FileProcessor.SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file format: {path.suffix}")

        try:
            with open(path, 'r', encoding='utf-8', errors='replace') as f:
                return f.read()
        except Exception as e:
            raise Exception(f"Error reading file: {str(e)}")


class OllamaClient:
    """Client for Ollama local LLM API."""

    def __init__(self, model: str = "glm-4.1", host: str = "http://localhost:11434"):
        self.model = model
        self.host = host
        self.api_url = f"{host}/api/generate"

    def is_available(self) -> bool:
        """Check if Ollama is running."""
        try:
            req = urllib.request.Request(
                f"{self.host}/api/tags",
                method='GET'
            )
            with urllib.request.urlopen(req, timeout=5) as response:
                return response.status == 200
        except Exception:
            return False

    def generate(self, prompt: str, system: Optional[str] = None) -> str:
        """Generate text using Ollama."""
        data = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        if system:
            data["system"] = system

        headers = {'Content-Type': 'application/json'}
        req = urllib.request.Request(
            self.api_url,
            data=json.dumps(data).encode('utf-8'),
            headers=headers,
            method='POST'
        )

        try:
            with urllib.request.urlopen(req, timeout=300) as response:
                result = json.loads(response.read().decode('utf-8'))
                return result.get('response', '')
        except Exception as e:
            raise Exception(f"Ollama generation error: {str(e)}")


class ContentTransformer:
    """Transform content into various formats."""

    SYSTEM_PROMPTS = {
        'summary': """You are a content summarization expert. Create a concise, well-structured summary of the provided content.
Focus on key points, main arguments, and important details. Use Markdown formatting.""",

        'mindmap': """You are a mind mapping expert. Convert the provided content into a hierarchical mind map structure.
Use Markdown bullet points with indentation to show hierarchy. Include main topics and sub-topics.""",

        'quiz': """You are an educational content creator. Generate a quiz based on the provided content.
Create 5-10 multiple choice questions with answers. Format as Markdown.""",

        'documentation': """You are a technical documentation expert. Convert the provided content into well-structured technical documentation.
Include sections like Overview, Key Concepts, Details, and Summary. Use Markdown formatting.""",

        'json': """You are a data structuring expert. Extract key information from the content and format it as a structured JSON object.
Return ONLY valid JSON without any markdown code blocks or explanations.""",

        'blog': """You are a content writer. Convert the provided content into an engaging blog post.
Include an introduction, main body with sections, and a conclusion. Use Markdown formatting.""",
    }

    FORMAT_PROMPTS = {
        'summary': "Please summarize the following content:\n\n{content}",
        'mindmap': "Please create a mind map from the following content:\n\n{content}",
        'quiz': "Please create a quiz based on the following content:\n\n{content}",
        'documentation': "Please create technical documentation from the following content:\n\n{content}",
        'json': "Please extract structured data as JSON from the following content:\n\n{content}",
        'blog': "Please convert the following content into a blog post:\n\n{content}",
    }

    def __init__(self, model: str = "glm-4.1"):
        self.ollama = OllamaClient(model=model)

    def transform(self, content: str, output_format: str) -> str:
        """Transform content to specified format."""
        if output_format not in self.FORMAT_PROMPTS:
            raise ValueError(f"Unsupported format: {output_format}")

        if not self.ollama.is_available():
            return self._fallback_transform(content, output_format)

        system = self.SYSTEM_PROMPTS.get(output_format)
        prompt = self.FORMAT_PROMPTS[output_format].format(content=content[:15000])

        return self.ollama.generate(prompt, system=system)

    def _fallback_transform(self, content: str, output_format: str) -> str:
        """Fallback transformation without AI."""
        if output_format == 'summary':
            lines = content.split('\n')
            summary_lines = []
            for line in lines[:50]:
                if line.strip():
                    summary_lines.append(line.strip())
                if len(summary_lines) >= 10:
                    break
            return "# Summary\n\n" + '\n\n'.join(summary_lines[:10])

        elif output_format == 'json':
            data = {
                "title": content[:100].split('\n')[0],
                "content_preview": content[:500],
                "word_count": len(content.split()),
                "line_count": len(content.split('\n'))
            }
            return json.dumps(data, indent=2, ensure_ascii=False)

        elif output_format == 'mindmap':
            lines = content.split('\n')
            mindmap = ["# Mind Map\n"]
            for i, line in enumerate(lines[:30]):
                if line.strip():
                    mindmap.append(f"- {line.strip()[:100]}")
            return '\n'.join(mindmap)

        else:
            return f"# {output_format.title()}\n\n{content[:3000]}"


class ContentMorph:
    """Main application class."""

    VERSION = "1.0.0"

    def __init__(self):
        self.fetcher = ContentFetcher()
        self.file_processor = FileProcessor()
        self.transformer = ContentTransformer()

    def process(self, source: str, output_format: str = 'summary', output_file: Optional[str] = None) -> str:
        """Process content from source and transform to specified format."""
        content = self._get_content(source)
        result = self.transformer.transform(content, output_format)

        if output_file:
            self._save_output(result, output_file)
            return f"Output saved to: {output_file}"

        return result

    def _get_content(self, source: str) -> str:
        """Get content from various sources."""
        source = source.strip()

        if source.startswith(('http://', 'https://')):
            print(f"🌐 Fetching content from URL: {source}")
            return self.fetcher.fetch_with_fallback(source)

        if Path(source).exists():
            print(f"📄 Reading file: {source}")
            return self.file_processor.read_file(source)

        print("📝 Processing raw text input")
        return source

    def _save_output(self, content: str, filepath: str):
        """Save output to file."""
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

    def list_formats(self) -> List[str]:
        """List available output formats."""
        return list(ContentTransformer.FORMAT_PROMPTS.keys())

    def check_ollama(self) -> bool:
        """Check if Ollama is available."""
        return self.transformer.ollama.is_available()


def create_cli():
    """Create and configure CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog='contentmorph',
        description='ContentMorph - Lightweight Multi-Source Content Intelligent Transformation Engine',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "https://example.com/article" --format summary
  %(prog)s ./document.txt --format mindmap -o output.md
  %(prog)s "Raw text content here..." --format json

Supported formats: summary, mindmap, quiz, documentation, json, blog
        """
    )

    parser.add_argument('source', help='Content source (URL, file path, or raw text)')
    parser.add_argument('-f', '--format', default='summary',
                       choices=['summary', 'mindmap', 'quiz', 'documentation', 'json', 'blog'],
                       help='Output format (default: summary)')
    parser.add_argument('-o', '--output', help='Output file path')
    parser.add_argument('-m', '--model', default='glm-4.1',
                       help='Ollama model to use (default: glm-4.1)')
    parser.add_argument('--list-formats', action='store_true',
                       help='List available output formats')
    parser.add_argument('--check', action='store_true',
                       help='Check if Ollama is available')
    parser.add_argument('-v', '--version', action='version', version=f'%(prog)s {ContentMorph.VERSION}')

    return parser


def main():
    """Main entry point."""
    parser = create_cli()
    args = parser.parse_args()

    app = ContentMorph()

    if args.list_formats:
        print("Available output formats:")
        for fmt in app.list_formats():
            print(f"  - {fmt}")
        return 0

    if args.check:
        if app.check_ollama():
            print("✅ Ollama is available and ready")
        else:
            print("❌ Ollama is not available")
            print("   Please install Ollama: https://ollama.com")
            print("   Fallback mode will be used (limited functionality)")
        return 0

    try:
        result = app.process(args.source, args.format, args.output)
        print(result)
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
