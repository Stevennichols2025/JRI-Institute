import re
import argparse
import json

def apply_rules(text, rules):
    """Apply JRI rewrite rules to text"""
    for rule in rules.get('rules', []):
        pattern = rule['pattern']
        replacement = rule['replacement']
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text

def main():
    parser = argparse.ArgumentParser(
        description='Apply JRI rewrite rules to a text file.'
    )
    parser.add_argument('input', help='Input text file')
    parser.add_argument('output', help='Output text file')
    parser.add_argument('--rules', required=True, help='JSON rules file')
    args = parser.parse_args()

    # Load rules (handle UTF-8 BOM)
    with open(args.rules, 'r', encoding='utf-8-sig') as f:
        rules = json.load(f)

    # Load input text
    with open(args.input, 'r', encoding='utf-8') as f:
        text = f.read()

    # Apply rules
    new_text = apply_rules(text, rules)

    # Write output
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(new_text)

    print(f'✅ Rewrite complete. Output written to {args.output}')

if __name__ == '__main__':
    main()
