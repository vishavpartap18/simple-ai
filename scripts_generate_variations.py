import os
import openai

# This script runs in GitHub Actions to generate content variations using OpenAI.
# Requires OPENAI_API_KEY in environment (set in GitHub Secrets).

openai.api_key = os.environ.get('OPENAI_API_KEY')

INPUT_DIR = 'content/newsletters'
OUTPUT_DIR = 'content/generated'

os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_variations(text, n=3):
    prompt = f"Generate {n} concise variations of the following newsletter content while preserving meaning and CTA. Output each variation separated by '===VAR===':\n\n{text}"
    resp = openai.ChatCompletion.create(
        model='gpt-4o-mini',
        messages=[{'role':'user','content':prompt}],
        max_tokens=800,
        temperature=0.7
    )
    content = resp['choices'][0]['message']['content']
    return content

def main():
    for fname in os.listdir(INPUT_DIR):
        if not fname.endswith('.md'):
            continue
        path = os.path.join(INPUT_DIR, fname)
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
        print(f'Generating variations for {fname}...')
        out = generate_variations(text, n=3)
        out_path = os.path.join(OUTPUT_DIR, fname)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(out)
        print(f'Wrote {out_path}')

if __name__ == '__main__':
    main()