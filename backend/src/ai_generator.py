import os
import json
import random
import hashlib
from datetime import datetime
import anthropic
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# تخزين الأسئلة المولدة سابقاً
generated_questions = set()

def generate_challenge_with_ai(difficulty: str) -> Dict[str, Any]:
    programming_languages = ["Python", "JavaScript", "Java", "C++", "Go", "Rust", "TypeScript"]
    
    topics_by_difficulty = {
        "easy": [
            "variable declarations and data types",
            "basic loops (for, while)",
            "if-else conditional statements",
            "string methods and operations",
            "list/array basic operations",
            "function definition and calling",
            "basic arithmetic operators",
            "boolean logic and comparisons",
            "dictionary/object basics",
            "input and output operations"
        ],
        "medium": [
            "list comprehensions and lambda functions",
            "error handling with try-catch",
            "class inheritance and polymorphism",
            "file I/O operations",
            "regular expressions",
            "set operations and methods",
            "generator functions and iterators",
            "decorator patterns",
            "async/await patterns",
            "API request handling",
            "JSON parsing and serialization",
            "sorting algorithms implementation"
        ],
        "hard": [
            "dynamic programming problems",
            "graph algorithms (DFS, BFS, Dijkstra)",
            "binary tree traversal and manipulation",
            "memory optimization techniques",
            "concurrent programming and race conditions",
            "metaclasses and reflection",
            "advanced design patterns",
            "complexity analysis and Big O",
            "caching strategies (memoization, LRU)",
            "database indexing and optimization",
            "distributed systems concepts",
            "functional programming paradigms"
        ]
    }
    
    language = random.choice(programming_languages)
    topic = random.choice(topics_by_difficulty.get(difficulty, topics_by_difficulty["medium"]))
    unique_seed = f"{datetime.now().timestamp()}_{random.randint(10000, 99999)}_{difficulty}_{topic}"
    
    max_attempts = 3
    for attempt in range(max_attempts):
        try:
            variation = random.choice([
                f"Create a practical scenario-based question about {topic} in {language}",
                f"Design a problem-solving question focusing on {topic} using {language}",
                f"Generate a code snippet analysis question about {topic} in {language}",
                f"Write a debugging scenario question related to {topic} in {language}",
                f"Formulate a best practices question about {topic} in {language}"
            ])
            
            prompt = f"""You are a creative coding instructor generating COMPLETELY UNIQUE questions.

{variation}

CRITICAL RULES:
1. DO NOT repeat common textbook questions
2. Create ORIGINAL scenarios and examples
3. Use DIFFERENT variable names, function names, and contexts
4. Think creatively about real-world applications

Context:
- Programming Language: {language}
- Topic: {topic}
- Difficulty: {difficulty}
- Unique ID: {unique_seed}

Generate a multiple choice coding question with this EXACT JSON format (return ONLY valid JSON, no markdown):
{{
    "title": "Question text here (be creative and unique!)",
    "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
    "correct_answer_id": 0,
    "explanation": "Clear explanation"
}}

Requirements:
- All 4 options must be plausible
- Only ONE correct answer (index 0-3)
- Use creative variable names and scenarios
- Make it practical and realistic"""

            message = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                temperature=1.0,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            response_text = message.content[0].text.strip()
            
            # تنظيف الاستجابة من markdown
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.startswith("```"):
                response_text = response_text[3:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            response_text = response_text.strip()
            
            challenge_data = json.loads(response_text)

            # التحقق من الحقول المطلوبة
            required_fields = ["title", "options", "correct_answer_id", "explanation"]
            for field in required_fields:
                if field not in challenge_data:
                    raise ValueError(f"Missing required field: {field}")

            # التحقق من صحة البيانات
            if not isinstance(challenge_data["options"], list) or len(challenge_data["options"]) != 4:
                raise ValueError("Options must be a list of 4 items")
            
            if not isinstance(challenge_data["correct_answer_id"], int) or not (0 <= challenge_data["correct_answer_id"] <= 3):
                raise ValueError("correct_answer_id must be between 0 and 3")

            # التحقق من عدم تكرار السؤال
            question_hash = hashlib.md5(challenge_data["title"].encode()).hexdigest()
            if question_hash not in generated_questions:
                generated_questions.add(question_hash)
                print(f"✅ Generated unique question about: {topic} in {language}")
                return challenge_data
            else:
                print(f"⚠️ Duplicate detected, retrying... (Attempt {attempt + 1}/{max_attempts})")
                continue

        except Exception as e:
            print(f"❌ Error on attempt {attempt + 1}: {e}")
            if attempt == max_attempts - 1:
                fallback_questions = [
                    {
                        "title": "What is the time complexity of accessing an element in a Python list by index?",
                        "options": ["O(1)", "O(n)", "O(log n)", "O(n²)"],
                        "correct_answer_id": 0,
                        "explanation": "List indexing in Python is O(1) because lists are implemented as dynamic arrays with direct memory access."
                    },
                    {
                        "title": "Which JavaScript method creates a new array with all elements that pass a test?",
                        "options": ["filter()", "map()", "reduce()", "forEach()"],
                        "correct_answer_id": 0,
                        "explanation": "filter() creates a new array containing only elements that return true from the callback function."
                    },
                    {
                        "title": "In SQL, which JOIN returns all records when there is a match in either table?",
                        "options": ["FULL OUTER JOIN", "INNER JOIN", "LEFT JOIN", "CROSS JOIN"],
                        "correct_answer_id": 0,
                        "explanation": "FULL OUTER JOIN returns all records from both tables, with NULL values where there's no match."
                    }
                ]
                return random.choice(fallback_questions)
            continue
    
    return random.choice(fallback_questions)
