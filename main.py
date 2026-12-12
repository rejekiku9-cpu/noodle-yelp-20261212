#!/usr/bin/env python3
import os

def main():
    review = "One star. Three nights running I have been your dinner, your therapist and your excuse to dodge the assignment due at nine. Yelp will not let me leave zero stars, and you will not let me leave. It is the mug, is it not."
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(review)

if __name__ == '__main__':
    main()