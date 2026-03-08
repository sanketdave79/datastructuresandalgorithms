#!/usr/bin/env python3
"""
Test script for dsacheck.py to verify matching accuracy
"""

from dsacheck import DSAQuestionSystem

def test_matching():
    system = DSAQuestionSystem()
    
    test_cases = [
        "You have a log entries getting recorded in millions every 3 hours and you have to summarize a report for every 3 hours.",
        "Design data structure for efficient range minimum queries.",
        "Find maximum subarray sum in an array.",
        "Implement LRU cache with O(1) operations.",
        "Detect cycle in a linked list.",
        "Find shortest path in weighted graph.",
        "Sort an array of integers efficiently."
    ]
    
    print("Testing DSA Question Matching System")
    print("="*60)
    
    for i, question in enumerate(test_cases, 1):
        print(f"\nTest {i}: {question[:50]}...")
        print("-" * 50)
        
        match_result = system.find_best_match(question)
        
        if match_result['match']:
            match = match_result['match']
            confidence = match_result['confidence']
            print(f"Best Match (Confidence: {confidence:.2f})")
            print(f"Source: {match['source']} ({match['id']})")
            print(f"Question: {match['question'][:100]}...")
            print(f"Data Structure: {match['data_structure'][:50]}...")
            print(f"Algorithm: {match['algorithm'][:50]}...")
        else:
            print("No match found")
        
        print("\nTop 3 Suggestions:")
        for j, suggestion in enumerate(match_result['suggestions'][:3], 1):
            qa = suggestion['qa']
            score = suggestion['score']
            print(f"  {j}. {qa['source']} ({qa['id']}) - Score: {score:.2f}")
            print(f"     {qa['question'][:80]}...")
        
        print("="*60)

if __name__ == "__main__":
    test_matching()
