#!/usr/bin/env python3
"""
Script de Geração de Documentação Automática para ERP.

Extrai docstrings, comentários e especificações técnicas do código
e gera documentação em Markdown estruturada para a tese de doutorado.

Uso:
    python scripts/generate_docs.py --source src/ --output docs/
"""

import os
import sys
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, field
from datetime import datetime
import inspect


@dataclass
class CodeElement:
    """Representa um elemento de código documentado."""
    name: str
    type: str  # 'class', 'function', 'module', 'constant'
    file_path: str
    line_number: int
    docstring: str = ""
    signature: str = ""
    children: List['CodeElement'] = field(default_factory=list)
    
    def to_markdown(self, level: int = 2) -> str:
        """Converte elemento para Markdown."""
        heading = "#" * level
        md = f"\n{heading} `{self.name}`\n\n"
        
        if self.signature:
            md += f"```python\n{self.signature}\n```\n\n"
        
        if self.docstring:
            md += self._clean_docstring(self.docstring) + "\n\n"
        
        md += f"📁 **Arquivo:** `{self.file_path}:{self.line_number}`\n\n"
        
        # Adiciona filhos
        for child in self.children:
            md += child.to_markdown(level + 1)
        
        return md
    
    @staticmethod
    def _clean_docstring(docstring: str) -> str:
        """Remove indentação desnecessária de docstring."""
        if not docstring:
            return ""
        
        lines = docstring.split('\n')
        # Remove linhas vazias iniciais e finais
        while lines and not lines[0].strip():
            lines.pop(0)
        while lines and not lines[-1].strip():
            lines.pop()
        
        # Encontra indentação mínima
        if not lines:
            return ""
        
        min_indent = float('inf')
        for line in lines[1:]:  # Ignora primeira linha
            if line.strip():
                indent = len(line) - len(line.lstrip())
                min_indent = min(min_indent, indent)
        
        if min_indent == float('inf'):
            min_indent = 0
        
        # Remove indentação
        processed = [lines[0]]
        for line in lines[1:]:
            if line.strip():
                processed.append(line[min_indent:])
            else:
                processed.append('')
        
        return '\n'.join(processed)


class DocsGenerator:
    """Gerador de documentação automática."""
    
    def __init__(self, source_dir: str, output_dir: str):
        self.source_dir = Path(source_dir)
        self.output_dir = Path(output_dir)
        self.elements: Dict[str, List[CodeElement]] = {}
        
    def generate(self):
        """Gera documentação completa."""
        print("🔍 Escaneando código-fonte...")
        self._scan_files()
        
        print("📝 Gerando documentação...")
        self._generate_docs()
        
        print(f"✅ Documentação gerada em: {self.output_dir}")
    
    def _scan_files(self):
        """Escaneia arquivos Python no diretório fonte."""
        for py_file in self.source_dir.rglob('*.py'):
            if '__pycache__' in str(py_file):
                continue
            
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Extrai elementos
                elements = self._extract_elements(content, str(py_file))
                if elements:
                    self.elements[str(py_file)] = elements
                    
            except Exception as e:
                print(f"⚠️  Erro ao processar {py_file}: {e}")
    
    def _extract_elements(self, content: str, file_path: str) -> List[CodeElement]:
        """Extrai elementos de código do arquivo."""
        elements = []
        lines = content.split('\n')
        
        # Encontra classes
        class_pattern = re.compile(r'^class\s+(\w+)\s*(?:\(([^)]*)\))?:')
        for i, line in enumerate(lines):
            match = class_pattern.match(line.strip())
            if match:
                class_name = match.group(1)
                bases = match.group(2) or ""
                
                # Extrai docstring
                docstring = self._get_docstring(lines, i + 1)
                
                element = CodeElement(
                    name=class_name,
                    type='class',
                    file_path=file_path,
                    line_number=i + 1,
                    docstring=docstring,
                    signature=f"class {class_name}({bases}):"
                )
                
                # Extrai métodos
                methods = self._extract_methods(lines, i + 1, class_name)
                element.children = methods
                
                elements.append(element)
        
        # Encontra funções de nível superior
        func_pattern = re.compile(r'^def\s+(\w+)\s*\(([^)]*)\):')
        for i, line in enumerate(lines):
            match = func_pattern.match(line.strip())
            if match and not self._is_inside_class(lines, i):
                func_name = match.group(1)
                params = match.group(2)
                
                docstring = self._get_docstring(lines, i + 1)
                
                element = CodeElement(
                    name=func_name,
                    type='function',
                    file_path=file_path,
                    line_number=i + 1,
                    docstring=docstring,
                    signature=f"def {func_name}({params}):"
                )
                elements.append(element)
        
        return elements
    
    def _extract_methods(self, lines: List[str], start: int, class_name: str) -> List[CodeElement]:
        """Extrai métodos de uma classe."""
        methods = []
        func_pattern = re.compile(r'^\s{4}def\s+(\w+)\s*\(([^)]*)\):')
        
        # Encontra o fim da classe
        class_end = len(lines)
        for i in range(start, len(lines)):
            if lines[i].strip() and not lines[i].startswith((' ', '\t')) and i > start:
                class_end = i
                break
        
        for i in range(start, class_end):
            match = func_pattern.match(lines[i])
            if match:
                method_name = match.group(1)
                params = match.group(2)
                
                docstring = self._get_docstring(lines, i + 1)
                
                method = CodeElement(
                    name=method_name,
                    type='function',
                    file_path='',
                    line_number=i + 1,
                    docstring=docstring,
                    signature=f"def {method_name}({params}):"
                )
                methods.append(method)
        
        return methods
    
    @staticmethod
    def _get_docstring(lines: List[str], start: int) -> str:
        """Extrai docstring após um elemento."""
        if start >= len(lines):
            return ""
        
        line = lines[start].strip()
        if line.startswith('"""') or line.startswith("'''"):
            quote = '"""' if line.startswith('"""') else "'''"
            
            if line.count(quote) >= 2:
                # Docstring de linha única
                return line.replace(quote, '').strip()
            
            # Docstring multilinha
            docstring_lines = [line.replace(quote, '').strip()]
            for i in range(start + 1, len(lines)):
                if quote in lines[i]:
                    docstring_lines.append(lines[i].split(quote)[0].strip())
                    break
                docstring_lines.append(lines[i].strip())
            
            return '\n'.join(docstring_lines)
        
        return ""
    
    @staticmethod
    def _is_inside_class(lines: List[str], current: int) -> bool:
        """Verifica se linha está dentro de uma classe."""
        for i in range(current - 1, -1, -1):
            line = lines[i]
            if line.strip().startswith('class '):
                return True
            if line and not line[0].isspace():
                return False
        return False
    
    def _generate_docs(self):
        """Gera arquivos de documentação Markdown."""
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Gera índice
        index_content = self._generate_index()
        with open(self.output_dir / 'API_REFERENCE.md', 'w', encoding='utf-8') as f:
            f.write(index_content)
        
        # Gera documentação por arquivo
        for file_path, elements in self.elements.items():
            doc_name = Path(file_path).stem
            content = f"# Documentação: {doc_name}\n\n"
            content += f"📁 **Arquivo:** `{file_path}`\n"
            content += f"📅 **Gerado em:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n"
            content += "---\n\n"
            
            for element in elements:
                content += element.to_markdown()
            
            # Salva arquivo
            output_file = self.output_dir / f"api_{doc_name}.md"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(content)
    
    def _generate_index(self) -> str:
        """Gera índice de documentação."""
        content = "# Referência Completa de APIs\n\n"
        content += f"📅 **Gerado em:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n"
        content += "## Módulos\n\n"
        
        for file_path in sorted(self.elements.keys()):
            elements = self.elements[file_path]
            doc_name = Path(file_path).stem
            
            content += f"### [{doc_name}](api_{doc_name}.md)\n\n"
            content += f"- **Arquivo:** `{file_path}`\n"
            content += f"- **Elementos:** {len(elements)}\n"
            content += "- **Itens:**\n"
            
            for element in elements:
                content += f"  - `{element.type}` **{element.name}**"
                if element.children:
                    content += f" ({len(element.children)} métodos)"
                content += "\n"
            
            content += "\n"
        
        return content


def main():
    """Ponto de entrada do script."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Gera documentação automática de código Python'
    )
    parser.add_argument(
        '--source', '-s',
        default='packages/markitdown/src/markitdown',
        help='Diretório de código-fonte'
    )
    parser.add_argument(
        '--output', '-o',
        default='docs/api',
        help='Diretório de saída'
    )
    
    args = parser.parse_args()
    
    generator = DocsGenerator(args.source, args.output)
    generator.generate()


if __name__ == '__main__':
    main()
