#!/usr/bin/env python3
import os

def main():
    review = "One star. Third night I've been dinner, therapist, and your excuse to dodge the assignment due at nine. Yelp won't let me leave zero stars, and you won't let me leave. It's the mug, isn't it?"
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(review)

if __name__ == '__main__':
    main()