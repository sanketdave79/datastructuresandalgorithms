#!/usr/bin/env python3
"""
DSA Question Answer System with Advanced Semantic Similarity
Uses sentence-transformers for true meaning-based comparison.
"""

import re
import os
from typing import List, Dict, Tuple
from difflib import SequenceMatcher
from sentence_transformers import SentenceTransformer, util
import torch

class DSAQuestionSystem:
    def __init__(self):
        self.qa_database = []
        self.model = None
        self.embeddings = None
        self.load_training_data()
        self.compute_embeddings()
    
    def load_training_data(self):
        """Load Q&A data from bigpicture.md and qabank.md"""
        
        # Load from bigpicture.md
        try:
            self.parse_bigpicture("bigpicture.md")
            print(f"Loaded {len([qa for qa in self.qa_database if qa['source'] == 'bigpicture'])} Q&A pairs from bigpicture.md")
        except FileNotFoundError:
            print("Warning: bigpicture.md not found")
        
        # Load from qabank.md
        try:
            self.parse_qabank("qabank.md")
            print(f"Loaded {len([qa for qa in self.qa_database if qa['source'] == 'qabank'])} Q&A pairs from qabank.md")
        except FileNotFoundError:
            print("Warning: qabank.md not found")
        
        print(f"Total Q&A pairs loaded: {len(self.qa_database)}")
    
    def compute_embeddings(self):
        """Compute semantic embeddings for all questions"""
        print("Computing semantic embeddings...")
        
        # Load a pre-trained sentence transformer model
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Extract all questions
        questions = [qa['question'] for qa in self.qa_database]
        
        # Compute embeddings
        self.embeddings = self.model.encode(questions, convert_to_tensor=True, show_progress_bar=True)
        print("Embeddings computed successfully!")
    
    def semantic_similarity(self, query: str, question_idx: int) -> float:
        """Calculate semantic similarity using cosine similarity of embeddings"""
        if self.embeddings is None:
            return 0.0
        
        # Encode the query
        query_embedding = self.model.encode(query, convert_to_tensor=True)
        
        # Calculate cosine similarity
        cos_sim = util.cos_sim(query_embedding, self.embeddings[question_idx])
        return float(cos_sim[0])
    
    def domain_similarity(self, query: str, text: str) -> float:
        """Calculate domain-specific similarity for DSA concepts"""
        # Enhanced DSA-specific concept mapping
        concept_groups = {
            'time_series_streaming': ['log', 'stream', 'time', 'hour', 'minute', 'second', 'interval', 'window', 'sliding', 'report', 'summary', 'aggregate', 'million', 'thousand', 'record', 'process', 'analyze', 'monitoring'],
            'range_query': ['range', 'minimum', 'maximum', 'sum', 'query', 'segment', 'interval', 'window', 'subarray', 'subsequence'],
            'cache_memory': ['cache', 'lru', 'fifo', 'evict', 'recent', 'access', 'memory', 'store', 'retrieve'],
            'graph_algorithms': ['graph', 'path', 'shortest', 'cycle', 'connected', 'node', 'edge', 'vertex', 'network', 'routing', 'navigation'],
            'tree_structures': ['tree', 'binary', 'search', 'traversal', 'depth', 'height', 'balanced', 'bst', 'hierarchical'],
            'array_operations': ['array', 'list', 'sort', 'search', 'subarray', 'maximum', 'minimum', 'sum', 'product', 'merge', 'partition'],
            'linked_structures': ['linked', 'list', 'node', 'pointer', 'reverse', 'cycle', 'detect', 'doubly'],
            'heap_priority': ['heap', 'priority', 'queue', 'min', 'max', 'kth', 'largest', 'smallest', 'extract'],
            'hash_mapping': ['hash', 'map', 'dictionary', 'key', 'value', 'lookup', 'frequency', 'group', 'pair'],
            'string_processing': ['string', 'substring', 'palindrome', 'anagram', 'pattern', 'match', 'replace'],
            'dynamic_programming': ['dp', 'dynamic', 'optimal', 'subproblem', 'overlap', 'memoization', 'fibonacci', 'knapsack'],
            'greedy_algorithms': ['greedy', 'optimal', 'local', 'choice', 'activity', 'selection', 'interval', 'scheduling']
        }
        
        query_concepts = set()
        text_concepts = set()
        
        for concept, keywords in concept_groups.items():
            if any(keyword in query.lower() for keyword in keywords):
                query_concepts.add(concept)
            if any(keyword in text.lower() for keyword in keywords):
                text_concepts.add(concept)
        
        if not query_concepts:
            return 0.0
        
        intersection = query_concepts.intersection(text_concepts)
        return len(intersection) / len(query_concepts)
    
    def parse_bigpicture(self, filename: str):
        """Parse Q&A pairs from bigpicture.md format"""
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split by Q## pattern
        questions = re.split(r'\n## Q\d+', content)
        
        for i, question_block in enumerate(questions[1:], 1):  # Skip first empty block
            if not question_block.strip():
                continue
                
            # Extract question
            question_match = re.search(r'### Question\s*\n(.*?)(?=\n\n|\n###|\*\*)', question_block, re.DOTALL)
            if not question_match:
                question_match = re.search(r'\*\*Question\*\*:\s*(.*?)(?=\n)', question_block)
            
            if not question_match:
                continue
                
            question = question_match.group(1).strip()
            
            # Extract answer
            answer_match = re.search(r'### Answer from sniper\.py\s*\n(.*?)(?=\n###|\n##|\Z)', question_block, re.DOTALL)
            if not answer_match:
                answer_match = re.search(r'\*\*Answer\*\*:\s*(.*?)(?=\n)', question_block)
            
            answer = answer_match.group(1).strip() if answer_match else "No answer found"
            
            # Extract data structure
            ds_match = re.search(r'### Data Structure Used\s*\n(.*?)(?=\n###|\n##|\Z)', question_block, re.DOTALL)
            if not ds_match:
                ds_match = re.search(r'\*\*Data Structure Used\*\*:\s*(.*?)(?=\n)', question_block)
            
            data_structure = ds_match.group(1).strip() if ds_match else "Not specified"
            
            # Extract algorithm
            algo_match = re.search(r'### Algorithm Used\s*\n(.*?)(?=\n###|\n##|\Z)', question_block, re.DOTALL)
            if not algo_match:
                algo_match = re.search(r'\*\*Algorithm Used\*\*:\s*(.*?)(?=\n)', question_block)
            
            algorithm = algo_match.group(1).strip() if algo_match else "Not specified"
            
            self.qa_database.append({
                'question': question,
                'answer': answer,
                'data_structure': data_structure,
                'algorithm': algorithm,
                'source': 'bigpicture',
                'id': f'BP_Q{i}'
            })
    
    def parse_qabank(self, filename: str):
        """Parse Q&A pairs from qabank.md format"""
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split by Q## pattern
        questions = re.split(r'\n### Q\d+', content)
        
        for i, question_block in enumerate(questions[1:], 1):  # Skip first empty block
            if not question_block.strip():
                continue
                
            # Extract question
            question_match = re.search(r'\*\*Question\*\*:\s*(.*?)(?=\n)', question_block)
            if not question_match:
                continue
                
            question = question_match.group(1).strip()
            
            # Extract answer
            answer_match = re.search(r'\*\*Answer\*\*:\s*(.*?)(?=\n)', question_block)
            answer = answer_match.group(1).strip() if answer_match else "No answer found"
            
            # Extract data structure
            ds_match = re.search(r'\*\*Data Structure\*\*:\s*(.*?)(?=\n)', question_block)
            data_structure = ds_match.group(1).strip() if ds_match else "Not specified"
            
            # Extract algorithm
            algo_match = re.search(r'\*\*Algorithm\*\*:\s*(.*?)(?=\n)', question_block)
            algorithm = algo_match.group(1).strip() if algo_match else "Not specified"
            
            self.qa_database.append({
                'question': question,
                'answer': answer,
                'data_structure': data_structure,
                'algorithm': algorithm,
                'source': 'qabank',
                'id': f'QB_Q{i}'
            })
    
    def find_best_match(self, query: str) -> Dict:
        """Find the best matching Q&A pair using advanced semantic similarity"""
        if not self.qa_database or self.embeddings is None:
            return {
                'match': None,
                'confidence': 0.0,
                'suggestions': []
            }
        
        best_match = None
        best_score = 0.0
        best_idx = -1
        
        # Separate bigpicture and qabank entries for priority processing
        bigpicture_indices = [i for i, qa in enumerate(self.qa_database) if qa['source'] == 'bigpicture']
        qabank_indices = [i for i, qa in enumerate(self.qa_database) if qa['source'] == 'qabank']
        
        # Search bigpicture.md first with higher priority
        all_indices = bigpicture_indices + qabank_indices
        
        for idx in all_indices:
            qa = self.qa_database[idx]
            
            # Calculate advanced semantic similarity score
            semantic_sim = self.semantic_similarity(query, idx)
            domain_sim = self.domain_similarity(query, qa['question'])
            text_sim = SequenceMatcher(None, query.lower(), qa['question'].lower()).ratio()
            
            # Weighted combination (50% semantic, 25% domain, 25% text similarity)
            # Add priority boost for bigpicture.md entries
            priority_boost = 0.1 if qa['source'] == 'bigpicture' else 0.0
            combined_score = 0.5 * semantic_sim + 0.25 * domain_sim + 0.25 * text_sim + priority_boost
            
            if combined_score > best_score:
                best_score = combined_score
                best_match = qa
                best_idx = idx
        
        # Get top 3 suggestions with priority consideration
        suggestions = []
        for idx in all_indices:
            qa = self.qa_database[idx]
            semantic_sim = self.semantic_similarity(query, idx)
            domain_sim = self.domain_similarity(query, qa['question'])
            text_sim = SequenceMatcher(None, query.lower(), qa['question'].lower()).ratio()
            priority_boost = 0.1 if qa['source'] == 'bigpicture' else 0.0
            combined_score = 0.5 * semantic_sim + 0.25 * domain_sim + 0.25 * text_sim + priority_boost
            
            suggestions.append({
                'qa': qa,
                'score': combined_score,
                'idx': idx
            })
        
        suggestions.sort(key=lambda x: x['score'], reverse=True)
        suggestions = suggestions[:3]
        
        return {
            'match': best_match,
            'confidence': best_score,
            'suggestions': suggestions,
            'best_idx': best_idx
        }
    
    def format_response(self, match_result: Dict) -> str:
        """Format the response for the user"""
        if not match_result['match'] or match_result['confidence'] < 0.3:
            return """
No strong semantic match found in the database.

However, based on advanced DSA pattern analysis, here are some suggestions:

**Answer Approach**: 
- Analyze the problem requirements carefully
- Consider time and space complexity constraints
- Think about edge cases and input validation
- Look for patterns in the problem statement

**Common Data Structures**:
- Arrays: For sequential data and random access
- Hash Maps: For fast lookups and key-value pairs
- Trees: For hierarchical data and efficient searching
- Graphs: For network problems and relationships
- Stacks/Queues: For LIFO/FIFO operations
- Heaps: For priority-based operations
- Tries: For prefix-based problems

**Algorithm Strategies**:
- Two Pointers: For array problems with pairs
- Sliding Window: For subarray/subsequence problems
- BFS/DFS: For graph and tree traversal
- Dynamic Programming: For optimization with overlapping subproblems
- Greedy: For making locally optimal choices
- Binary Search: For sorted data searching

Try rephrasing your question with more technical terms for better matching.
"""
        
        match = match_result['match']
        confidence = match_result['confidence']
        
        response = f"""
Advanced Semantic Match Found (Confidence: {confidence:.2f})

**Question**: {match['question']}

**Suggested Answer**:
{match['answer']}

**Recommended Data Structure**:
{match['data_structure']}

**Algorithm to Use**:
{match['algorithm']}

**Source**: {match['source']} ({match['id']})
"""
        
        # Add alternative suggestions
        if len(match_result['suggestions']) > 1:
            response += "\n" + "="*50 + "\n"
            response += "**Alternative Semantic Suggestions**:\n\n"
            
            for i, suggestion in enumerate(match_result['suggestions'][1:], 1):
                alt_qa = suggestion['qa']
                alt_confidence = suggestion['score']
                response += f"**Alternative {i}** (Confidence: {alt_confidence:.2f}):\n"
                response += f"Question: {alt_qa['question']}\n"
                response += f"Data Structure: {alt_qa['data_structure']}\n"
                response += f"Algorithm: {alt_qa['algorithm']}\n\n"
        
        return response
    
    def process_question_from_file(self, filename: str = "q.txt"):
        """Read question from file and provide suggestions"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                question = f.read().strip()
            
            if not question:
                return "Error: Question file is empty."
            
            print(f"Processing Question with Semantic Analysis: '{question}'")
            print("="*60)
            
            match_result = self.find_best_match(question)
            response = self.format_response(match_result)
            
            return response
            
        except FileNotFoundError:
            return f"Error: File '{filename}' not found. Please create a file with your question."
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    def interactive_mode(self):
        """Interactive mode for asking multiple questions"""
        print("Advanced DSA Question Answer System with Semantic Similarity")
        print("Type 'quit' to exit, 'file' to read from q.txt")
        print("="*50)
        
        while True:
            question = input("\nEnter your DSA question: ").strip()
            
            if question.lower() == 'quit':
                print("Goodbye!")
                break
            elif question.lower() == 'file':
                response = self.process_question_from_file()
                print(response)
                continue
            elif not question:
                continue
            
            print("\n" + "="*60)
            match_result = self.find_best_match(question)
            response = self.format_response(match_result)
            print(response)

def main():
    """Main function to run the advanced DSA question system"""
    print("Initializing Advanced Semantic DSA System...")
    system = DSAQuestionSystem()
    
    # Check if q.txt exists and process it
    if os.path.exists("q.txt"):
        print("Found q.txt, processing question with semantic analysis...")
        response = system.process_question_from_file()
        print(response)
        
        # Ask if user wants interactive mode
        choice = input("\nWould you like to enter interactive mode? (y/n): ").strip().lower()
        if choice == 'y':
            system.interactive_mode()
    else:
        print("q.txt not found, entering interactive semantic mode...")
        print("You can also create a q.txt file with your question.")
        system.interactive_mode()

if __name__ == "__main__":
    main()
