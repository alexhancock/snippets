#!/usr/bin/env python3
"""
Script to extract content[0].text from the second object in a JSONL file
"""
import json
import sys

def extract_content_text(jsonl_file):
    """Extract content[0].text from the second object in a JSONL file"""
    try:
        with open(jsonl_file, 'r') as f:
            lines = f.readlines()
        
        if len(lines) < 2:
            print("Error: JSONL file must have at least 2 lines", file=sys.stderr)
            return None
        
        # Parse the second line (index 1)
        second_object = json.loads(lines[1].strip())
        
        # Extract content[0].text
        if 'content' in second_object and len(second_object['content']) > 0:
            if 'text' in second_object['content'][0]:
                return second_object['content'][0]['text']
            else:
                print("Error: content[0] does not have 'text' field", file=sys.stderr)
                return None
        else:
            print("Error: Second object does not have 'content' field or content is empty", file=sys.stderr)
            return None
            
    except FileNotFoundError:
        print(f"Error: File '{jsonl_file}' not found", file=sys.stderr)
        return None
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in line 2 - {e}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return None

def main():
    if len(sys.argv) != 2:
        print("Usage: python extract_content.py <jsonl_file>")
        sys.exit(1)
    
    jsonl_file = sys.argv[1]
    text_content = extract_content_text(jsonl_file)
    
    if text_content is not None:
        print(text_content)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
