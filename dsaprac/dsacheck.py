#!/usr/bin/env python3
"""
DSA Question Answer System
Trained on bigpicture.md and qabank.md to provide suggestions for DSA questions.
Uses semantic similarity for better matching.
"""

import re
import os
from typing import List, Dict, Tuple
from difflib import SequenceMatcher
import math

class DSAQuestionSystem:
    def __init__(self):
        self.qa_database = []
        self.load_training_data()
    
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
    
    def semantic_similarity(self, text1: str, text2: str) -> float:
        """Calculate semantic similarity using TF-IDF and cosine similarity"""
        # Simple TF-IDF implementation for semantic comparison
        def tokenize(text):
            # Extract meaningful tokens
            tokens = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
            # Filter out common stop words
            stop_words = {'the', 'and', 'for', 'are', 'with', 'this', 'that', 'from', 'they', 'have', 'been', 'has', 'had', 'was', 'were', 'will', 'would', 'could', 'should', 'may', 'might', 'can', 'shall', 'must'}
            return [token for token in tokens if token not in stop_words and len(token) > 2]
        
        def compute_tf_idf(documents):
            # Compute TF-IDF vectors
            vocab = set()
            for doc in documents:
                vocab.update(tokenize(doc))
            vocab = sorted(vocab)
            
            tfidf_vectors = []
            for doc in documents:
                tokens = tokenize(doc)
                tf = {}
                for token in tokens:
                    tf[token] = tf.get(token, 0) + 1
                
                tfidf = []
                for term in vocab:
                    tf_score = tf.get(term, 0) / len(tokens) if tokens else 0
                    df = sum(1 for d in documents if term in tokenize(d))
                    idf = math.log(len(documents) / (df + 1)) if df > 0 else 0
                    tfidf.append(tf_score * idf)
                
                tfidf_vectors.append(tfidf)
            
            return tfidf_vectors, vocab
        
        # Compute TF-IDF for both texts
        documents = [text1, text2]
        tfidf_vectors, vocab = compute_tf_idf(documents)
        
        if len(tfidf_vectors) < 2:
            return 0.0
        
        # Calculate cosine similarity
        vec1, vec2 = tfidf_vectors[0], tfidf_vectors[1]
        
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        norm1 = math.sqrt(sum(a * a for a in vec1))
        norm2 = math.sqrt(sum(b * b for b in vec2))
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return dot_product / (norm1 * norm2)
    
    def domain_similarity(self, query: str, text: str) -> float:
        """Calculate domain-specific similarity for DSA concepts"""
        # DSA-specific concept mapping
        concept_groups = {
            'time_series': ['log', 'stream', 'time', 'hour', 'minute', 'second', 'interval', 'window', 'sliding', 'report', 'summary', 'aggregate', 'million', 'thousand'],
            'range_query': ['range', 'minimum', 'maximum', 'sum', 'query', 'segment', 'interval', 'window'],
            'cache': ['cache', 'lru', 'fifo', 'evict', 'recent', 'access'],
            'graph': ['graph', 'path', 'shortest', 'cycle', 'connected', 'node', 'edge', 'vertex'],
            'tree': ['tree', 'binary', 'search', 'traversal', 'depth', 'height', 'balanced', 'bst'],
            'array': ['array', 'list', 'sort', 'search', 'subarray', 'maximum', 'minimum', 'sum', 'product'],
            'linked_list': ['linked', 'list', 'node', 'pointer', 'reverse', 'cycle', 'detect'],
            'heap': ['heap', 'priority', 'queue', 'min', 'max', 'kth', 'largest', 'smallest'],
            'hash': ['hash', 'map', 'dictionary', 'key', 'value', 'lookup', 'frequency', 'group']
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
        
        # Split by Q## pattern (more specific pattern)
        questions = re.split(r'\n## Q\d+', content)
        
        for i, question_block in enumerate(questions[1:], 1):  # Skip first empty block
            if not question_block.strip():
                continue
                
            # Extract question - look for ### Question or **Question**:
            question_match = re.search(r'### Question\s*\n(.*?)(?=\n\n|\n###|\*\*)', question_block, re.DOTALL)
            if not question_match:
                question_match = re.search(r'\*\*Question\*\*:\s*(.*?)(?=\n)', question_block)
            
            if not question_match:
                continue
                
            question = question_match.group(1).strip()
            
            # Extract answer - look for ### Answer from sniper.py or **Answer**:
            answer_match = re.search(r'### Answer from sniper\.py\s*\n(.*?)(?=\n###|\n##|\Z)', question_block, re.DOTALL)
            if not answer_match:
                answer_match = re.search(r'\*\*Answer\*\*:\s*(.*?)(?=\n)', question_block)
            
            answer = answer_match.group(1).strip() if answer_match else "No answer found"
            
            # Extract data structure - look for ### Data Structure Used or **Data Structure Used**:
            ds_match = re.search(r'### Data Structure Used\s*\n(.*?)(?=\n###|\n##|\Z)', question_block, re.DOTALL)
            if not ds_match:
                ds_match = re.search(r'\*\*Data Structure Used\*\*:\s*(.*?)(?=\n)', question_block)
            
            data_structure = ds_match.group(1).strip() if ds_match else "Not specified"
            
            # Extract algorithm - look for ### Algorithm Used or **Algorithm Used**:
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
    
    def similarity_score(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts using SequenceMatcher"""
        return SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
    
    def keyword_similarity(self, query: str, text: str) -> float:
        """Calculate keyword-based similarity"""
        # Extract keywords (important technical terms)
        query_keywords = set(re.findall(r'\b(?:array|list|tree|graph|stack|queue|heap|hash|sort|search|find|implement|design|algorithm|data structure|linked|binary|balanced|priority|median|range|minimum|maximum|sum|product|substring|palindrome|anagram|cycle|reverse|merge|remove|add|insert|delete|traversal|depth|breadth|shortest|longest|minimum|maximum|optimal|efficient|complexity|time|space|log|report|summary|interval|sliding|window|stream|million|hour|aggregate|group|bucket|segment|partition)\b', query.lower()))
        
        text_keywords = set(re.findall(r'\b(?:array|list|tree|graph|stack|queue|heap|hash|sort|search|find|implement|design|algorithm|data structure|linked|binary|balanced|priority|median|range|minimum|maximum|sum|product|substring|palindrome|anagram|cycle|reverse|merge|remove|add|insert|delete|traversal|depth|breadth|shortest|longest|minimum|maximum|optimal|efficient|complexity|time|space|log|report|summary|interval|sliding|window|stream|million|hour|aggregate|group|bucket|segment|partition)\b', text.lower()))
        
        if not query_keywords:
            return 0.0
        
        intersection = query_keywords.intersection(text_keywords)
        return len(intersection) / len(query_keywords)
    
    def find_best_match(self, query: str) -> Dict:
        """Find the best matching Q&A pair using semantic similarity with bigpicture.md priority"""
        if not self.qa_database:
            return {
                'match': None,
                'confidence': 0.0,
                'suggestions': []
            }
        
        best_match = None
        best_score = 0.0
        
        # Separate bigpicture and qabank entries for priority processing
        bigpicture_entries = [qa for qa in self.qa_database if qa['source'] == 'bigpicture']
        qabank_entries = [qa for qa in self.qa_database if qa['source'] == 'qabank']
        
        # Search bigpicture.md first with higher priority
        all_entries = bigpicture_entries + qabank_entries
        
        for qa in all_entries:
            # Calculate combined semantic similarity score
            semantic_sim = self.semantic_similarity(query, qa['question'])
            domain_sim = self.domain_similarity(query, qa['question'])
            text_sim = SequenceMatcher(None, query.lower(), qa['question'].lower()).ratio()
            
            # Weighted combination (40% semantic, 30% domain, 30% text similarity)
            # Add priority boost for bigpicture.md entries
            priority_boost = 0.15 if qa['source'] == 'bigpicture' else 0.0
            combined_score = 0.4 * semantic_sim + 0.3 * domain_sim + 0.3 * text_sim + priority_boost
            
            if combined_score > best_score:
                best_score = combined_score
                best_match = qa
        
        # Get top 3 suggestions with priority consideration
        suggestions = []
        for qa in all_entries:
            semantic_sim = self.semantic_similarity(query, qa['question'])
            domain_sim = self.domain_similarity(query, qa['question'])
            text_sim = SequenceMatcher(None, query.lower(), qa['question'].lower()).ratio()
            priority_boost = 0.15 if qa['source'] == 'bigpicture' else 0.0
            combined_score = 0.4 * semantic_sim + 0.3 * domain_sim + 0.3 * text_sim + priority_boost
            
            suggestions.append({
                'qa': qa,
                'score': combined_score
            })
        
        suggestions.sort(key=lambda x: x['score'], reverse=True)
        suggestions = suggestions[:3]
        
        return {
            'match': best_match,
            'confidence': best_score,
            'suggestions': suggestions
        }
    
    def format_response(self, match_result: Dict) -> str:
        """Format the response for the user"""
        if not match_result['match'] or match_result['confidence'] < 0.3:
            return """
No strong match found in the database.

However, based on common DSA patterns, here are some general suggestions:

**Answer Approach**: 
- Analyze the problem requirements carefully
- Consider time and space complexity constraints
- Think about edge cases and input validation

**Common Data Structures**:
- Arrays: For sequential data and random access
- Hash Maps: For fast lookups and key-value pairs
- Trees: For hierarchical data and efficient searching
- Graphs: For network problems and relationships
- Stacks/Queues: For LIFO/FIFO operations

**Algorithm Strategies**:
- Two Pointers: For array problems with pairs
- Sliding Window: For subarray/subsequence problems
- BFS/DFS: For graph and tree traversal
- Dynamic Programming: For optimization with overlapping subproblems
- Greedy: For making locally optimal choices

Try rephrasing your question or check if it matches any of the low-confidence suggestions below.
"""
        
        match = match_result['match']
        confidence = match_result['confidence']
        
        response = f"""
Best Match Found (Confidence: {confidence:.2f})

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
            response += "**Alternative Suggestions**:\n\n"
            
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
            
            print(f"Processing Question: '{question}'")
            print("="*60)
            
            match_result = self.find_best_match(question)
            response = self.format_response(match_result)
            
            return response
            
        except FileNotFoundError:
            return f"Error: File '{filename}' not found. Please create the file with your question."
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    def interactive_mode(self):
        """Interactive mode for asking multiple questions"""
        print("DSA Question Answer System")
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
    """Main function to run the DSA question system"""
    system = DSAQuestionSystem()
    
    # Check if q.txt exists and process it
    if os.path.exists("q.txt"):
        print("Found q.txt, processing question from file...")
        response = system.process_question_from_file()
        print(response)
        
        # Ask if user wants interactive mode
        choice = input("\nWould you like to enter interactive mode? (y/n): ").strip().lower()
        if choice == 'y':
            system.interactive_mode()
    else:
        print("q.txt not found, entering interactive mode...")
        print("You can also create a q.txt file with your question.")
        system.interactive_mode()

if __name__ == "__main__":
    main()
