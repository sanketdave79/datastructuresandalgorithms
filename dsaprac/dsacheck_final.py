#!/usr/bin/env python3
import re, os, torch
from sentence_transformers import SentenceTransformer, util
from difflib import SequenceMatcher

class DSAQuestionSystem:
    def __init__(self):
        self.qa_database = []
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.embeddings = None
        self.concept_embeddings = {}
        self.load_training_data()
        self.compute_embeddings()
    
    def load_training_data(self):
        for filename, parser in [("bigpicture.md", self.parse_bigpicture), ("qabank.md", self.parse_qabank)]:
            try:
                parser(filename)
                print(f"Loaded {len([qa for qa in self.qa_database if qa['source'] == filename.split('.')[0]])} from {filename}")
            except FileNotFoundError:
                print(f"Warning: {filename} not found")
        print(f"Total: {len(self.qa_database)} Q&A pairs")
    
    def compute_embeddings(self):
        print("Computing embeddings...")
        questions = [qa['question'] for qa in self.qa_database]
        self.embeddings = self.model.encode(questions, convert_to_tensor=True)
        print("Done!")
    
    def precompute_concept_embeddings(self):
        """Pre-compute concept embeddings to avoid repeated encoding"""
        print("Pre-computing concept embeddings...")
        concept_descriptions = {
            'time_series_processing': "processing time-based data streams logs reports aggregating intervals windows",
            'range_query_operations': "range queries minimum maximum sum segment window subarray operations",
            'cache_memory_management': "cache LRU FIFO eviction memory access recent storage retrieval",
            'graph_algorithms': "graph shortest path cycle detection connected nodes edges traversal routing",
            'tree_structures': "tree binary search traversal depth height balanced hierarchical data",
            'array_operations': "array sorting searching subarray maximum minimum merge partition operations",
            'linked_list_structures': "linked list node pointer reverse cycle detection traversal",
            'heap_priority_operations': "heap priority queue min max kth largest smallest extract",
            'hash_based_structures': "hash map dictionary key value lookup frequency grouping mapping",
            'financial_systems': "financial bank loan credit risk assessment trading ledger money transactions",
            'decision_systems': "decision making evaluation classification approval denial determine should",
            'trading_systems': "trading crypto cryptocurrency order book buy sell exchange market ledger",
            'data_processing': "process record client data information management system"
        }
        
        for concept, description in concept_descriptions.items():
            self.concept_embeddings[concept] = self.model.encode(description, convert_to_tensor=True)
        
        print("Concept embeddings pre-computed!")
    
    def semantic_similarity(self, query, idx):
        if self.embeddings is None: return 0.0
        query_emb = self.model.encode(query, convert_to_tensor=True)
        return float(util.cos_sim(query_emb, self.embeddings[idx]))
    
    def domain_similarity(self, query, text):
        # Use cached query embedding to avoid repeated encoding
        if not hasattr(self, '_query_cache'):
            self._query_cache = {}
        
        # Get or compute query embedding
        if query not in self._query_cache:
            self._query_cache[query] = self.model.encode(query, convert_to_tensor=True)
        query_emb = self._query_cache[query]
        
        # Get or compute text embedding  
        if not hasattr(self, '_text_cache'):
            self._text_cache = {}
        if text not in self._text_cache:
            self._text_cache[text] = self.model.encode(text, convert_to_tensor=True)
        text_emb = self._text_cache[text]
        
        query_concepts = set()
        text_concepts = set()
        
        # Use pre-computed concept embeddings for fast similarity
        for concept, concept_emb in self.concept_embeddings.items():
            # Compute similarity with query
            query_sim = float(util.cos_sim(query_emb, concept_emb))
            if query_sim > 0.3:
                query_concepts.add(concept)
            
            # Compute similarity with text
            text_sim = float(util.cos_sim(text_emb, concept_emb))
            if text_sim > 0.3:
                text_concepts.add(concept)
        
        if not query_concepts:
            return 0.0
        
        intersection = query_concepts.intersection(text_concepts)
        return len(intersection) / len(query_concepts)
    
    def parse_bigpicture(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        questions = re.split(r'\n## Q\d+', content)
        
        for i, block in enumerate(questions[1:], 1):
            if not block.strip(): continue
            
            q_match = re.search(r'### Question\s*\n(.*?)(?=\n\n|\n###|\*\*)', block, re.DOTALL)
            if not q_match: q_match = re.search(r'\*\*Question\*\*:\s*(.*?)(?=\n)', block)
            if not q_match: continue
            
            question = q_match.group(1).strip()
            
            a_match = re.search(r'### Answer from sniper\.py\s*\n(.*?)(?=\n###|\n##|\Z)', block, re.DOTALL)
            if not a_match: a_match = re.search(r'\*\*Answer\*\*:\s*(.*?)(?=\n)', block)
            answer = a_match.group(1).strip() if a_match else "No answer"
            
            ds_match = re.search(r'### Data Structure Used\s*\n(.*?)(?=\n###|\n##|\Z)', block, re.DOTALL)
            if not ds_match: ds_match = re.search(r'\*\*Data Structure Used\*\*:\s*(.*?)(?=\n)', block)
            data_structure = ds_match.group(1).strip() if ds_match else "Not specified"
            
            algo_match = re.search(r'### Algorithm Used\s*\n(.*?)(?=\n###|\n##|\Z)', block, re.DOTALL)
            if not algo_match: algo_match = re.search(r'\*\*Algorithm Used\*\*:\s*(.*?)(?=\n)', block)
            algorithm = algo_match.group(1).strip() if algo_match else "Not specified"
            
            self.qa_database.append({
                'question': question, 'answer': answer, 'data_structure': data_structure,
                'algorithm': algorithm, 'source': 'bigpicture', 'id': f'BP_Q{i}'
            })
    
    def parse_qabank(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        questions = re.split(r'\n### Q\d+', content)
        
        for i, block in enumerate(questions[1:], 1):
            if not block.strip(): continue
            
            q_match = re.search(r'\*\*Question\*\*:\s*(.*?)(?=\n)', block)
            if not q_match: continue
            question = q_match.group(1).strip()
            
            a_match = re.search(r'\*\*Answer\*\*:\s*(.*?)(?=\n)', block)
            answer = a_match.group(1).strip() if a_match else "No answer"
            
            ds_match = re.search(r'\*\*Data Structure\*\*:\s*(.*?)(?=\n)', block)
            data_structure = ds_match.group(1).strip() if ds_match else "Not specified"
            
            algo_match = re.search(r'\*\*Algorithm\*\*:\s*(.*?)(?=\n)', block)
            algorithm = algo_match.group(1).strip() if algo_match else "Not specified"
            
            self.qa_database.append({
                'question': question, 'answer': answer, 'data_structure': data_structure,
                'algorithm': algorithm, 'source': 'qabank', 'id': f'QB_Q{i}'
            })
    
    def find_best_match(self, query):
        if not self.qa_database or self.embeddings is None:
            return {'match': None, 'confidence': 0.0, 'suggestions': []}
        
        # Cache query embedding once for this search
        if not hasattr(self, '_query_cache'):
            self._query_cache = {}
        if query not in self._query_cache:
            self._query_cache[query] = self.model.encode(query, convert_to_tensor=True)
        query_emb = self._query_cache[query]
        
        bigpicture_indices = [i for i, qa in enumerate(self.qa_database) if qa['source'] == 'bigpicture']
        qabank_indices = [i for i, qa in enumerate(self.qa_database) if qa['source'] == 'qabank']
        all_indices = bigpicture_indices + qabank_indices
        
        best_match, best_score, best_idx = None, 0.0, -1
        
        # Pre-compute domain similarity for query once
        query_domain_concepts = set()
        for concept, concept_emb in self.concept_embeddings.items():
            query_sim = float(util.cos_sim(query_emb, concept_emb))
            if query_sim > 0.3:
                query_domain_concepts.add(concept)
        
        for idx in all_indices:
            qa = self.qa_database[idx]
            semantic_sim = self.semantic_similarity(query, idx)
            
            # Fast domain similarity using cached text embeddings
            if not hasattr(self, '_text_cache'):
                self._text_cache = {}
            if qa['question'] not in self._text_cache:
                self._text_cache[qa['question']] = self.model.encode(qa['question'], convert_to_tensor=True)
            text_emb = self._text_cache[qa['question']]
            
            text_domain_concepts = set()
            for concept, concept_emb in self.concept_embeddings.items():
                text_sim = float(util.cos_sim(text_emb, concept_emb))
                if text_sim > 0.3:
                    text_domain_concepts.add(concept)
            
            domain_sim = len(query_domain_concepts.intersection(text_domain_concepts)) / len(query_domain_concepts) if query_domain_concepts else 0.0
            text_sim = SequenceMatcher(None, query.lower(), qa['question'].lower()).ratio()
            
            priority_boost = 0.1 if qa['source'] == 'bigpicture' else 0.0
            combined_score = 0.6 * semantic_sim + 0.2 * domain_sim + 0.2 * text_sim + priority_boost
            
            if combined_score > best_score:
                best_score, best_match, best_idx = combined_score, qa, idx
        
        suggestions = []
        for idx in all_indices:
            qa = self.qa_database[idx]
            semantic_sim = self.semantic_similarity(query, idx)
            
            # Use cached text embedding for domain similarity
            text_emb = self._text_cache[qa['question']]
            text_domain_concepts = set()
            for concept, concept_emb in self.concept_embeddings.items():
                text_sim = float(util.cos_sim(text_emb, concept_emb))
                if text_sim > 0.3:
                    text_domain_concepts.add(concept)
            
            domain_sim = len(query_domain_concepts.intersection(text_domain_concepts)) / len(query_domain_concepts) if query_domain_concepts else 0.0
            text_sim = SequenceMatcher(None, query.lower(), qa['question'].lower()).ratio()
            priority_boost = 0.1 if qa['source'] == 'bigpicture' else 0.0
            combined_score = 0.6 * semantic_sim + 0.2 * domain_sim + 0.2 * text_sim + priority_boost
            suggestions.append({'qa': qa, 'score': combined_score})
        
        suggestions.sort(key=lambda x: x['score'], reverse=True)
        
        return {'match': best_match, 'confidence': best_score, 'suggestions': suggestions[:3]}
    
    def format_response(self, result):
        if not result['match'] or result['confidence'] < 0.3:
            return "No strong match found. Try rephrasing with technical terms."
        
        match = result['match']
        response = f"""Semantic Match (Confidence: {result['confidence']:.2f})
Question: {match['question']}
Answer: {match['answer']}
Data Structure: {match['data_structure']}
Algorithm: {match['algorithm']}
Source: {match['source']} ({match['id']})"""
        
        if len(result['suggestions']) > 1:
            response += "\n\nAlternatives:\n"
            for i, s in enumerate(result['suggestions'][1:], 1):
                response += f"{i}. {s['qa']['source']} ({s['qa']['id']}) - {s['score']:.2f}\n"
                response += f"   Data Structure: {s['qa']['data_structure']}\n"
                response += f"   Algorithm: {s['qa']['algorithm']}\n"
        
        return response
    
    def process_question_from_file(self, filename="q.txt"):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                question = f.read().strip()
            if not question: return "Empty file"
            print(f"Query: {question}")
            result = self.find_best_match(question)
            return self.format_response(result)
        except FileNotFoundError:
            return f"File '{filename}' not found"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def interactive_mode(self):
        print("Semantic DSA System - 'quit' to exit, 'file' for q.txt")
        while True:
            question = input("\nQuestion: ").strip()
            if question.lower() == 'quit': break
            if question.lower() == 'file':
                print(self.process_question_from_file())
            elif question:
                result = self.find_best_match(question)
                print(self.format_response(result))

def main():
    system = DSAQuestionSystem()
    if os.path.exists("q.txt"):
        print("Processing q.txt...")
        print(system.process_question_from_file())
        if input("\nInteractive mode? (y/n): ").strip().lower() == 'y':
            system.interactive_mode()
    else:
        print("No q.txt found. Interactive mode:")
        system.interactive_mode()

if __name__ == "__main__":
    main()
